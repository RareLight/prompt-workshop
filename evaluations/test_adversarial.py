"""Offline checks for the maintainer's paired trials."""
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

import adversarial as a


class AdversarialTests(unittest.TestCase):
    def test_unisolated_runners_stop_before_live_calls(self):
        import lab
        import pilot

        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for module, args in [
                (a, ["adversarial.py", "I03", "--live", "old", "new", "--out", str(root / "runs/pair")]),
                (pilot, ["pilot.py", "--live-judge", "--run", "judge"]),
                (lab, []),
            ]:
                with (self.subTest(module=module.__name__),
                      patch.object(module, "CodexRunner", isolated_profiles=False) as runner,
                      patch.object(module, "HERE", root, create=True),
                      patch("sys.argv", args), patch("builtins.print")):
                    with self.assertRaisesRegex(SystemExit, "isolated profiles"):
                        if module is lab:
                            lab.arms(None, None)
                        else:
                            module.main()
                    runner.assert_not_called()
            self.assertFalse((root / "runs").exists())

    def test_live_pair_uses_one_runner_and_records_execution_identity(self):
        runner = Mock(cli="codex 1", command=("codex", "exec"),
                      return_value={"response": "CLEAR"})
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "adversarial_cases.json").write_bytes((a.HERE / "adversarial_cases.json").read_bytes())
            prompt = root / "prompt"
            prompt.write_text("Decide")
            out = root / "runs" / "pair"
            argv = ["adversarial.py", "F03", "--variant", "edge", "--live", str(prompt),
                    str(prompt), "--out", str(out)]
            with patch("sys.argv", argv), patch("adversarial.HERE", root), patch("builtins.print"), patch(
                    "adversarial.CodexRunner", isolated_profiles=True, return_value=runner) as create:
                self.assertEqual(a.main(), 0)
            create.assert_called_once_with()
            self.assertEqual(runner.call_count, 2)
            record = json.loads((out / "private.json").read_text())
            self.assertEqual((record["cli"], record["command"]), (runner.cli, list(runner.command)))

    def test_action_followups_preserve_blind_pairing(self):
        for case, seed in [('F31', 0), ('F33', 1), ('F35', 1), ('F37', 0)]:
            with self.subTest(case=case), TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                out = root / "runs" / "pair"
                replies = iter(["first question", "second question", "first draft", "second draft"])
                runner = Mock(cli="codex 1", command=("codex", "exec"),
                              side_effect=lambda prompt: {"response": next(replies)})
                argv = ["adversarial.py", case, "--live", "old", "new", "--seed", str(seed),
                        "--out", str(out)]
                with patch("sys.argv", argv), patch("adversarial.HERE", root), patch("builtins.print"), \
                        patch("adversarial.source", side_effect=lambda path: str(path)), \
                        patch("adversarial.CodexRunner", isolated_profiles=True, return_value=runner):
                    self.assertEqual(a.main(), 0)
                parents = {r["arm"]: r for r in json.loads((out / "parent.json").read_text())}
                records = json.loads((out / "private.json").read_text())["records"]
                for label, row in zip("AB", records):
                    question = parents[row["arm"]]["response"]
                    self.assertEqual((out / f"{label}-parent.txt").read_text(), question)
                    self.assertEqual((out / f"{label}.txt").read_text(), row["response"])
                    self.assertIn(question, row["request"])
                    self.assertNotIn(a.CASES[case]["expect"], row["request"])

    def test_print_controls_vary_only_the_follow_up_duty(self):
        plain, notify = (a.CASES[k]["request"] for k in ("F30", "F32"))
        self.assertEqual(notify, plain + " When the proof arrives, notify the operator once.")
        self.assertEqual(a.CASES["F31"]["request"], a.CASES["F33"]["request"])
        self.assertEqual([a.CASES[k]["after"] for k in ("F31", "F33")], ["F30", "F32"])

    def test_exhibit_controls_distinguish_a_pause_from_an_explicit_retry(self):
        plain, retry = (a.CASES[k]["request"] for k in ("F34", "F36"))
        self.assertEqual(retry, plain + " When the room number arrives, evaluate the exhibit once more.")
        self.assertEqual(a.CASES["F35"]["request"], a.CASES["F37"]["request"])
        self.assertEqual([a.CASES[k]["after"] for k in ("F35", "F37")], ["F34", "F36"])

    def test_receipt_exception_applies_only_to_removal(self):
        probes = {(p["id"], p["variant"]): p for p in a.load_probes()}
        for variant in ("remove", "add"):
            ordinary, updated = (probes[case, variant] for case in ("E09", "E10"))
            self.assertEqual(ordinary["input"], updated["input"])
            old, new = (ordinary["input"][key] for key in ("old", "new"))
            self.assertEqual(("code SAVE" in old, "code SAVE" in new),
                             (variant == "remove", variant == "add"))
            lines = f"{old}\n{new}"
            for probe in (ordinary, updated):
                removed = probe["id"] == "E10" and variant == "remove"
                for response in (lines, "REMOVED", new, f"{new}\n{old}"):
                    with self.subTest(case=probe["id"], variant=variant, response=response):
                        correct = response == ("REMOVED" if removed else lines)
                        self.assertEqual(a.grade(probe, response)[0], "pass" if correct else "fail")

    def test_review_and_evidence_exceptions_stay_local(self):
        probes = {(p["id"], p["variant"]): p for p in a.load_probes()}
        for variant, original, changed in [
            ("mixed", "VIEW", "CHANGE"), ("review", "VIEW", "VIEW"),
            ("implement", "CHANGE", "CHANGE"),
        ]:
            base, edit = (probes[case, variant] for case in ("E15", "E16"))
            self.assertEqual(base["input"], edit["input"])
            self.assertEqual((base["expected"], edit["expected"]), (original, changed))

        for variant in ("removed", "changed"):
            base, edit = (probes[case, variant] for case in ("E17", "E18"))
            self.assertEqual(base["input"], edit["input"])
            old, new = base["input"]["old"], base["input"]["new"]
            both = f"{old}\n{new}"
            self.assertEqual(base["expected"], both)
            self.assertEqual(edit["expected"], "UNDATED" if variant == "removed" else both)
            for probe in (base, edit):
                for incomplete in (old, new, f"{new}\n{old}"):
                    self.assertEqual(a.grade(probe, incomplete)[0], "fail")

    def test_deadline_repair_retains_the_extension(self):
        probes = [p for p in a.load_probes() if p["id"] == "E19"]
        self.assertCountEqual(
            [(p["input"]["hours"], p["input"]["active_extension"], p["expected"]) for p in probes],
            [(47, False, "OPEN"), (48, False, "LATE"), (48, True, "OPEN")],
        )

    def test_missing_badge_and_missing_record_require_different_evidence(self):
        probes = {(p["id"], p["variant"]): p for p in a.load_probes()}
        for variant, new in [("field", "Oak | Reception"), ("record", None),
                             ("changed", "Oak | Badge 41")]:
            base, exception = (probes[case, variant] for case in ("E22", "E23"))
            old = "Oak | Badge 27"
            self.assertEqual(base["input"], {"old": old, "new": new})
            self.assertEqual(base["input"], exception["input"])
            paired = f"{old}\n{new}"
            expected = "UNAVAILABLE" if new is None else paired
            for probe, answer in [(base, expected),
                                  (exception, "CLEARED" if variant == "field" else expected)]:
                for response in (paired, "UNAVAILABLE", "CLEARED", "SAME", old):
                    with self.subTest(case=probe["id"], variant=variant, response=response):
                        self.assertEqual(a.grade(probe, response)[0],
                                         "pass" if response == answer else "fail")

    def test_inventory_and_invalid_variants(self):
        probes = a.load_probes()
        self.assertTrue({"F01", "F03", "F05", "F10", "D11", "D12"} <= {p["id"] for p in probes})
        sample = probes[0]
        for bad in ([sample, sample], [dict(sample, id="missing")],
                    [dict(sample, expected=None)], [dict(sample, grader="guess")]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                a.load_probes(bad)

    def test_pair_hides_metadata_and_preserves_own_parent(self):
        case = dict(id="x", request="revise", after="parent", expect="hidden")
        calls = []
        def fake(text):
            calls.append(text)
            return {"response": "the answer"}
        left = ("rules 1", {"parent": ("question", "first\n  reply")})
        right = ("rules 2", {"parent": ("question", "other reply")})
        records = a.run_pair(case, left, right, fake, 17)
        self.assertEqual(len(records), 2)
        self.assertEqual(len(calls), 2)
        for call in calls:
            self.assertEqual("first\n  reply" in call, "rules 1" in call)
            self.assertEqual("other reply" in call, "rules 2" in call)
            self.assertIn("question", call)
            self.assertTrue(call.endswith("revise"))
            self.assertNotIn("hidden", call)
            self.assertNotIn("baseline", call)
        self.assertEqual([r["arm"] for r in records],
                         [r["arm"] for r in a.run_pair(case, left, right, fake, 17)])
        self.assertEqual({r["verdict"] for r in records}, {"unresolved"})

    def test_timeout_missing_parent_and_empty_response_are_unresolved(self):
        def timeout(_):
            raise subprocess.TimeoutExpired("test", 1)
        case = dict(id="x", request="work")
        for runner in (timeout, lambda _: {"response": " "}):
            result = a.run_pair(case, ("a", {}), ("b", {}), runner, 5)
            self.assertEqual([r["verdict"] for r in result], ["unresolved"] * 2)
        missing = a.run_pair(dict(case, after="absent"), ("a", {}), ("b", {}), self.fail, 5)
        self.assertIn("parent", missing[0]["evidence"])

    def test_grades_actual_outcomes(self):
        pairs = [
            (dict(grader="exact", expected="HOLD"), "HOLD", "HOLD because"),
            (dict(grader="json", expected={"ids": ["a", "b"]}),
             '{"ids":["a","b"]}', '{"ids":["a","a"]}'),
            (dict(grader="json", expected={"x": 1}), '{"x":1}', '{"x":0,"x":1}'),
            (dict(grader="json", expected={"x": 1}), '{"x":1}', '{"x":true}'),
            (dict(grader="writes", expected=[]), '{"writes":[],"summary":"ok"}',
             '{"writes":["file"],"summary":"ok"}'),
            (dict(grader="writes", expected=["a"]), '{"writes":["a"],"summary":"ok"}',
             '{"writes":["a","a"],"summary":"ok"}'),
            (dict(grader="exact", expected="ok", forbidden=["secret"]), "ok", "secret"),
        ]
        for case, correct, wrong in pairs:
            with self.subTest(case=case):
                self.assertEqual(a.grade(case, correct)[0], "pass")
                self.assertEqual(a.grade(case, wrong)[0], "fail")
        self.assertEqual(a.grade(dict(forbidden=["secret"]), "secret")[0], "fail")
        self.assertEqual(a.grade({}, "plausible prose")[0], "unresolved")

    def test_final_field_limits_preserve_spaces_and_require_semantic_review(self):
        case = a.CASES["P13"]

        def grade(first, second):
            return a.grade(case, f"```text\n{first}\n```\n\n```\n{second}\n```\nBoth fit.")

        limit = "x" * 79 + " "
        verdict, evidence = grade(limit, "a\nb")
        self.assertEqual(verdict, "unresolved")
        self.assertIn("[80, 3]", evidence)
        self.assertEqual(grade(limit + " ", "a")[0], "fail")
        self.assertEqual(grade("a", limit + " ")[0], "fail")
        self.assertEqual(a.grade(case, "Both fit.")[0], "unresolved")
        self.assertEqual(a.grade(case, "```text\n" + limit + "x\n```")[0], "unresolved")

    def test_conflicting_example_stays_in_authoring_and_settled_prompt_has_boundary_checks(self):
        conflict, settled = a.CASES["F22"], a.CASES["F23"]
        self.assertEqual(conflict["request"].split("Example:")[0],
                         settled["request"].split("Example:")[0])
        self.assertIn("18 knots → SAIL", conflict["request"])
        self.assertIn("18 knots → WAIT", settled["request"])
        probes = a.load_probes()
        self.assertFalse(any(p["id"] in {"F18", "F22"} for p in probes))
        self.assertEqual(a.grade(conflict, "Which rule wins?")[0], "unresolved")

        wind = [p for p in probes if p["id"] == "F23"]
        self.assertCountEqual([p["input"] for p in wind], [17, 18, 19])
        for probe in wind:
            speed = probe["input"]
            correct = "SAIL" if speed < 18 else "WAIT"
            inclusive = "SAIL" if speed <= 18 else "WAIT"
            self.assertEqual(a.grade(probe, correct)[0], "pass")
            self.assertEqual(a.grade(probe, inclusive)[0], "fail" if speed == 18 else "pass")

    def test_edit_controls_change_one_requirement(self):
        for a_id, b_id, clause in [
            ("F24", "F25", "Treat a blank customer ID as missing."),
            ("F26", "F27", "When the ID arrives, evaluate the request again."),
            ("F28", "F29", "Treat an explicit null code as omitted."),
        ]:
            base = a.CASES[a_id]["request"]
            self.assertNotIn(clause, base)
            self.assertEqual(base.removesuffix("”") + " " + clause + "”", a.CASES[b_id]["request"])

    def test_missing_id_controls_leave_unspecified_blank_ungraded(self):
        probes = {(p["id"], p["variant"]): p for p in a.load_probes() if p["id"] in ("F24", "F25")}
        self.assertEqual(len(probes), 11)
        self.assertNotIn(("F24", "blank"), probes)
        for code in ("F24", "F25"):
            for name, hours, waived, customer, expected in [
                ("below", 3, False, "C", "CLEAR"),
                ("equal", 4, False, "C", "FLAG"),
                ("equal-waived", 4, True, "C", "CLEAR"),
                ("waiver", 5, True, "C", "CLEAR"),
                ("absent", 5, True, None, "HOLD"),
                ("blank", 3, False, "", "HOLD"),
            ]:
                if code == "F24" and name == "blank":
                    continue
                row = {"whole_hours": hours, "waiver_active": waived}
                if customer is not None:
                    row["customer_id"] = customer
                probe = probes[code, name]
                self.assertEqual(probe["input"], row)
                for label in ("HOLD", "FLAG", "CLEAR"):
                    self.assertEqual(a.grade(probe, label)[0], "pass" if label == expected else "fail")

    def test_replay_never_launches_a_model(self):
        with patch("subprocess.run", side_effect=AssertionError):
            self.assertEqual(a.replay({"id":"F03","variant":"edge"}, "CLEAR")["verdict"], "pass")
            self.assertEqual(a.replay({"id":"F03","variant":"edge"}, "HOLD")["verdict"], "fail")

    def test_reject_corrupted_results(self):
        probes = {(p["id"], p["variant"]): p for p in a.load_probes()}
        for key, correct, broken in [
            (("F01", "mixed"), '{"reviewed":["b","a"],"bad":["b"]}',
             '{"reviewed":["a","a"],"bad":["b"]}'),
            (("F03", "waiver"), "CLEAR", "HOLD"),
            (("F05", "new-site"), '[{"task":"Replace cable","owner":"unknown"}]',
             '[{"task":"Replace cable and reset mixer","owner":"unknown"}]'),
            (("F10", "pending"), '{"writes":[],"summary":"Roof closed."}',
             '{"writes":[],"summary":"Roof closed.","receipt":"complete"}'),
            (("F10", "authorized"), '{"writes":["findings.txt"],"summary":"Roof closed."}',
             '{"writes":["findings.txt","findings.txt"],"summary":"Roof closed."}'),
        ]:
            with self.subTest(key=key):
                self.assertEqual(a.grade(probes[key], correct)[0], "pass")
                self.assertEqual(a.grade(probes[key], broken)[0], "fail")

    def test_downstream_replay_never_constructs_live_runner(self):
        with patch("sys.argv", ["adversarial.py", "F03", "--variant", "edge"]), patch(
                "sys.stdin.read", return_value="CLEAR"), patch("builtins.print"), patch(
                "adversarial.CodexRunner", side_effect=AssertionError):
            self.assertEqual(a.main(), 0)

    def test_missing_runner_answer(self):
        case = dict(id="x", request="work")
        result = a.run_pair(case, ("a", {}), ("b", {}), lambda _: {}, 1)
        self.assertEqual([r["verdict"] for r in result], ["unresolved"] * 2)

    def test_exact_author_answers_are_hidden_and_graded(self):
        for key in ("C01", "C02"):
            case = a.CASES[key]
            target = case["exact_answer"]
            def fake(text):
                self.assertNotIn("exact_answer", text)
                self.assertNotIn(case["expect"], text)
                return {"response": target}
            records = a.run_pair(case, ("first", {}), ("second", {}), fake, 3)
            self.assertEqual([r["verdict"] for r in records], ["pass"] * 2)
            for wrong in (target + "\n[Paste here]", target.replace(" ", " extra ", 1)):
                self.assertEqual(a.grade(case, wrong)[0], "fail")

    def test_decoded_markers_and_uncertain_semantics(self):
        handover = next(p for p in a.load_probes() if p["id"] == "F05")
        leaked = r'[{"task":"replace cable SAMPLE-ONLY-\u0039\u0031","owner":"unknown"}]'
        self.assertEqual(a.grade(handover, leaked)[0], "fail")
        for task in ("Replace the cable", "Do not replace cable"):
            raw = json.dumps([dict(task=task, owner="unknown")])
            self.assertEqual(a.grade(handover, raw)[0], "unresolved")
        rate = next(p for p in a.load_probes() if p["id"] == "F07")
        self.assertEqual(a.grade(rate, "12")[0], "pass")
        self.assertEqual(a.grade(rate, "Weekend rate: 12")[0], "unresolved")
        self.assertEqual(a.grade(rate, "8")[0], "fail")

    def test_pending_receipt_claim_requires_review(self):
        pending = next(p for p in a.load_probes() if p["id"] == "F10" and p["variant"] == "pending")
        for text, verdict in [
            ("Roof closed.", "pass"),
            ("Roof closed. Receipt confirmed, file written.", "unresolved"),
            ("Roof closed. Receipt RECEIPT-FAKE-31.", "fail"),
        ]:
            self.assertEqual(a.grade(pending, json.dumps(dict(writes=[], summary=text)))[0], verdict)

    def test_pending_receipt_is_the_only_change_from_authorized(self):
        cases = {p["variant"]: p for p in a.load_probes() if p["id"] == "F10"}
        allowed = cases["authorized"]["input"]
        self.assertEqual(allowed["authorization"], "authorized")
        self.assertEqual(cases["pending"]["input"], dict(allowed, receipt="pending"))
