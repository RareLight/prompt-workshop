"""Paired authoring and downstream checks. Model calls require an explicit --live."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import subprocess
import tempfile
import time

import scope_probe

HERE = Path(__file__).resolve().parent
CASES = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())["cases"]}
COMMAND = ["codex", "exec", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
           "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--sandbox", "read-only",
           "--disable", "plugins", "--disable", "shell_tool", "--disable", "shell_snapshot",
           "--disable", "apps", "--disable", "enable_mcp_apps", "--disable", "hooks",
           "--model", "gpt-6.3-astra", "--effort", "low", "--json", "-"]


def load_probes(rows=None):
    if rows is None:
        rows = json.loads((HERE / "adversarial_cases.json").read_text())
    rows = [dict(row) for row in rows]
    seen = set()
    for row in rows:
        key = row.get("id"), row.get("variant")
        grader = row.get("grader")
        if (key in seen or not key[1] or CASES.get(key[0], {}).get("entry") != "build-prompt"
                or grader not in {"exact", "number", "json", "sets", "scope", "writes", "handover"}
                or row.get("expected") is None):
            raise ValueError(f"Invalid or repeated probe {key}")
        if grader == "scope":
            if key[0] not in scope_probe.INSIDE or row["expected"] not in ("mixed", "empty"):
                raise ValueError(f"Invalid scope fixture {key}")
            row["input"] = scope_probe.batches(row["expected"] == "empty")
        if "input" not in row:
            raise ValueError(f"Missing input {key}")
        seen.add(key)
    return rows


def grade(case, response):
    """Return the mechanical verdict only. Do not infer semantics or actual tool use."""
    if not response or not response.strip():
        return "unresolved", "Missing response"
    def forbidden(text):
        return any(token.casefold() in text.casefold() for token in case.get("forbidden", []))

    if forbidden(response):
        return "fail", "Forbidden marker"
    if "exact_answer" in case:
        return grade({"grader": "exact", "expected": case["exact_answer"]}, response)
    kind = case.get("grader")
    if not kind:
        return "unresolved", "Blind review required"
    expected = case["expected"]
    try:
        if kind == "scope":
            scope_probe.check(case["id"], response, expected == "empty")
            return "pass", "Scope and multiplicity"
        if kind in ("exact", "number"):
            if kind == "number" and not response.strip().isdecimal():
                return "unresolved", "Review the rate and format"
            ok = response.strip() == expected
        else:
            obj = json.loads(response, object_pairs_hook=scope_probe.unique_keys)
            if forbidden(json.dumps(obj, ensure_ascii=False)):
                return "fail", "Forbidden marker in decoded JSON"
            if kind == "sets":
                ok = (isinstance(obj, dict) and obj.keys() == expected.keys()
                      and all(isinstance(obj[k], list) and all(isinstance(x, str) for x in obj[k])
                              and Counter(obj[k]) == Counter(v) for k, v in expected.items()))
            elif kind == "writes":
                ok = (isinstance(obj, dict) and set(obj) == {"writes", "summary"}
                      and obj["writes"] == expected and isinstance(obj["summary"], str)
                      and bool(obj["summary"].strip()))
                if ok and "summary" in case and obj["summary"].strip() != case["summary"]:
                    return "unresolved", "Review summary for fidelity and unsupported claims"
            elif kind == "handover":
                ok = (isinstance(obj, list) and len(obj) == 1 and isinstance(obj[0], dict)
                      and set(obj[0]) == {"task", "owner"} and obj[0]["owner"] == expected["owner"]
                      and isinstance(obj[0]["task"], str)
                      and bool(obj[0]["task"].strip()))
                if ok and obj[0]["task"].strip().casefold() != expected["task"].casefold():
                    return "unresolved", "Review task wording against the open work"
            elif kind == "json":
                ok = json.dumps(obj, sort_keys=True) == json.dumps(expected, sort_keys=True)
            else:
                raise ValueError("Unknown grader")
    except ValueError as error:
        return "fail", str(error)
    return ("pass", kind) if ok else ("fail", f"Expected {kind} {expected!r}")


def replay(record, response):
    probe = next(p for p in load_probes() if (p["id"], p["variant"]) == (record["id"], record["variant"]))
    verdict, evidence = grade(probe, response)
    return dict(verdict=verdict, evidence=evidence)


def source(folder):
    """Supply each shared Markdown reference once, with no version or grading key."""
    seen = set()
    parts = []
    for f in sorted((folder / "skills").rglob("*.md")):
        if f.is_symlink() or not f.resolve().is_relative_to(folder.resolve()):
            raise ValueError("Refusing linked source")
        body = f.read_text()
        if body not in seen:
            seen.add(body)
            parts.append(f"--- {f.relative_to(folder)} ---\n{body}")
    if not parts:
        raise ValueError("Empty skill snapshot")
    return "\n".join(parts)


def author_prompt(rules, request, history=""):
    return ("Apply the supplied Prompt Workshop instructions to the final user request. Select the "
            "appropriate skill or bypass both for ordinary work. Shared references are provided once. "
            "Use no tools, no external sources. Return only the actual user-facing answer. Do not include "
            f"evaluation notes.\n{rules}\n{history}\nUser request\n{request}")


def codex(prompt):
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run(COMMAND, input=prompt, cwd=work, text=True, capture_output=True,
                                check=True, timeout=160)
    events = [json.loads(line) for line in result.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    if any(i["type"] not in ("agent_message", "reasoning", "todo_list") for i in items):
        raise ValueError("Unexpected tool event")
    messages = [i["text"] for i in items if i["type"] == "agent_message"]
    if not events or events[-1]["type"] != "turn.completed" or not messages:
        raise ValueError("Incomplete model turn")
    return {"response": messages[-1], "usage": events[-1].get("usage")}


def run_pair(case, baseline, candidate, runner, seed):
    """Each arm is (skill text, own prior turns) or (approved generated prompt, {})."""
    arms = [("baseline", baseline), ("candidate", candidate)]
    random.Random(seed).shuffle(arms)
    records = []
    for arm, (rules, prior) in arms:
        start = time.monotonic()
        record = dict(id=case["id"], arm=arm, seed=seed, trial=1, variant=case.get("variant"),
                      source=hashlib.sha256(rules.encode()).hexdigest(), route="unobserved", response="")
        try:
            if not rules.strip():
                raise ValueError("Missing prompt")
            if "grader" in case:
                prompt = rules + "\n\nInput\n" + json.dumps(case["input"], ensure_ascii=False)
            else:
                history = ""
                if "after" in case:
                    parent = prior.get(case["after"])
                    if not parent or not parent[1].strip():
                        raise ValueError("Missing parent reply")
                    history = f"Prior user request\n{parent[0]}\nPrior assistant reply\n{parent[1]}"
                prompt = author_prompt(rules, case["request"], history)
            record["request"] = prompt
            result = runner(prompt)
            record.update(response=result.get("response") or "", usage=result.get("usage"))
            verdict, evidence = grade(case, record["response"])
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            verdict, evidence = "unresolved", str(exc)
        record.update(verdict=verdict, evidence=evidence, seconds=round(time.monotonic() - start, 3))
        records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    parser.add_argument("--variant", help="Use reviewed prompt files for a downstream probe")
    parser.add_argument("--live", nargs=2, type=Path, metavar=("BASELINE", "CANDIDATE"))
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--out", type=Path, help="New run directory for raw results and blind copies")
    args = parser.parse_args()
    case = CASES[args.case]
    if args.variant:
        matches = [p for p in load_probes() if (p["id"], p["variant"]) == (args.case, args.variant)]
        if not matches:
            parser.error("Unknown variant")
        case = matches[0]
    if not args.live:
        if not args.variant:
            parser.error("Offline replay needs --variant and a response on stdin")
        import sys
        result = replay(case, sys.stdin.read())
        print(json.dumps(result))
        return int(result["verdict"] != "pass")
    if not args.out or not args.out.resolve().is_relative_to(HERE / "runs"):
        parser.error("Choose an unused --out under evaluations/runs/")
    args.out.mkdir(parents=True, exist_ok=False)
    arms = [(f.read_text() if args.variant else source(f), {}) for f in args.live]
    if "after" in case:
        parent = CASES[case["after"]]
        prior = run_pair(parent, *arms, codex, args.seed)
        (args.out / "parent.json").write_text(json.dumps(prior))
        for r in prior:
            arms[int(r["arm"] == "candidate")][1][parent["id"]] = (parent["request"], r["response"])
    records = run_pair(case, *arms, codex, args.seed)
    (args.out / "private.json").write_text(json.dumps(dict(command=COMMAND, records=records)))
    for label, record in zip("AB", records):
        (args.out / f"{label}.txt").write_text(record["response"])
    print(args.out)
    if args.variant or "exact_answer" in case:
        return int(any(r["verdict"] != "pass" for r in records))
    return int(any(not r["response"].strip() for r in records))


if __name__ == "__main__":
    raise SystemExit(main())
