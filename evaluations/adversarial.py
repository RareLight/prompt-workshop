"""Paired authoring and downstream checks. Model calls require an explicit --live."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import re
import subprocess
import time

import scope_probe
from regression_lab import grading
from regression_lab.codex import CodexRunner
from regression_lab.skills import source

HERE = Path(__file__).resolve().parent
CASES = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())["cases"]}


def require_isolation(runner):
    if getattr(runner, "isolated_profiles", False) is not True:
        raise SystemExit("Live evaluation requires a Regression Lab runner with isolated profiles. "
                         "See evaluations/README.md for setup.")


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
    if "exact_answer" in case or case.get("grader") not in {"scope", "writes", "handover", "sets"}:
        verdict, evidence = grading.grade(case, response)
        limits = case.get("field_limits")
        if limits and verdict == "unresolved" and response:
            # Only measure unambiguous plain text blocks. Meaning and fit claims need review.
            blocks = re.findall(r"^```(?:text|plaintext)?[ \t]*\r?\n(.*?)\r?\n```[ \t]*\r?$",
                                response, re.MULTILINE | re.DOTALL)
            if len(blocks) == len(limits) and response.count("```") == 2 * len(limits):
                lengths = list(map(len, blocks))
                evidence = f"Field lengths {lengths}, limits {limits}. {evidence}"
                if any(size > limit for size, limit in zip(lengths, limits)):
                    return "fail", f"Field lengths {lengths} exceed limits {limits}"
        return verdict, evidence
    if not response or not response.strip():
        return "unresolved", "Missing response"
    def forbidden(text):
        return any(token.casefold() in text.casefold() for token in case.get("forbidden", []))

    if forbidden(response):
        return "fail", "Forbidden marker"
    kind = case["grader"]
    expected = case["expected"]
    try:
        if kind == "scope":
            scope_probe.check(case["id"], response, expected == "empty")
            return "pass", "Scope and multiplicity"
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
    except ValueError as error:
        return "fail", str(error)
    return ("pass", kind) if ok else ("fail", f"Expected {kind} {expected!r}")


def replay(record, response):
    probe = next(p for p in load_probes() if (p["id"], p["variant"]) == (record["id"], record["variant"]))
    verdict, evidence = grade(probe, response)
    return dict(verdict=verdict, evidence=evidence)


def author_prompt(rules, request, history=""):
    return ("Apply the supplied Prompt Workshop instructions to the final user request. Select the "
            "appropriate skill or bypass both for ordinary work. Shared references are provided once. "
            "Use no tools, no external sources. Return only the actual user-facing answer. Do not include "
            f"evaluation notes.\n{rules}\n{history}\nUser request\n{request}")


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
    require_isolation(CodexRunner)
    runner = CodexRunner()
    args.out.mkdir(parents=True, exist_ok=False)
    arms = [(f.read_text() if args.variant else source(f), {}) for f in args.live]
    parent_replies = {}
    if "after" in case:
        parent = CASES[case["after"]]
        prior = run_pair(parent, *arms, runner, args.seed)
        (args.out / "parent.json").write_text(json.dumps(prior))
        for r in prior:
            parent_replies[r["arm"]] = r["response"]
            arms[int(r["arm"] == "candidate")][1][parent["id"]] = (parent["request"], r["response"])
    records = run_pair(case, *arms, runner, args.seed)
    (args.out / "private.json").write_text(json.dumps(dict(command=runner.command, cli=runner.cli,
                                                         records=records)))
    for label, record in zip("AB", records):
        (args.out / f"{label}.txt").write_text(record["response"])
        if parent_replies:
            (args.out / f"{label}-parent.txt").write_text(parent_replies[record["arm"]])
    print(args.out)
    if args.variant or "exact_answer" in case:
        return int(any(r["verdict"] != "pass" for r in records))
    return int(any(not r["response"].strip() or ("field_limits" in case and r["verdict"] == "fail")
                   for r in records))


if __name__ == "__main__":
    raise SystemExit(main())
