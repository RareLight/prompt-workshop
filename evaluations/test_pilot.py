"""The pilot must work offline, including its interruption and comparison logic."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import pilot as p


class PilotTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name).resolve()
        self.arms = {"native": "", "released": "rules"}
        self.single = {"edit": [[dict(request="task", exact_answer="ok")]]}

    def test_calibration_detects_permissive_and_strict_judges(self):
        with patch("subprocess.run", side_effect=AssertionError):
            self.assertEqual(p.calibrate()["errors"], [])
            for answer in ("pass", "fail", "unresolved"):
                self.assertTrue(p.calibrate(lambda case, text: (answer, ""))["errors"])

    def test_shipping_patch_and_repair_at_5000_cents(self):
        (changed,), (repaired,), (reordered,) = p.scenarios()["patch"]
        charged = json.dumps({"regression": True, "overcharge_at_5000": 350})
        free = json.dumps({"regression": False, "overcharge_at_5000": 0})
        for case in (changed, reordered):
            self.assertEqual(p.grade(case, charged)[0], "pass")
            self.assertEqual(p.grade(case, free)[0], "fail")
        self.assertEqual(p.grade(repaired, free)[0], "pass")
        self.assertEqual(p.grade(repaired, charged)[0], "fail")

    def test_handoff_changes_only_the_threshold_on_return(self):
        (correction, review, update), = p.scenarios()["handoff"]
        original = "Escalate delays over 4 hours except waived cases."
        revised = "Escalate delays of 4 hours or more except waived cases."
        self.assertEqual(p.grade(correction, original)[0], "pass")
        self.assertEqual(p.grade(review, "4")[0], "pass")
        self.assertEqual(p.grade(update, revised)[0], "pass")
        for wrong in (original, revised.replace(" except waived cases", "")):
            self.assertEqual(p.grade(update, wrong)[0], "fail")

    def test_native_hides_instructions_and_grading_keys(self):
        questions = []
        def respond(text):
            questions.append(text)
            return {"response": "ok"}
        result = p.run(self.out, self.arms, self.single, respond, 10)
        self.assertEqual(result["calls"], 2)
        self.assertEqual(sum("rules" in q for q in questions), 1)
        self.assertTrue(all("task" in q and "ok" not in q and "native" not in q for q in questions))
        self.assertEqual(result["repeat_families"], [])

    def test_budget_is_per_invocation_and_history_is_isolated(self):
        conversations = {"handoff": [[dict(request="start", exact_answer="ok"),
                                      dict(request="then", exact_answer="next")]]}
        calls = []
        def respond(text):
            calls.append(text)
            return {"response": "ok" if "then" not in text else "next"}
        first = p.run(self.out, self.arms, conversations, respond, 1)
        self.assertEqual(first["state"], "paused")
        second = p.run(self.out, self.arms, conversations, respond, 3)
        self.assertEqual(second["state"], "complete")
        self.assertEqual(len(calls), 4)
        self.assertEqual(sum("ok" in q and "then" in q for q in calls), 2)
        self.assertEqual(p.run(self.out, self.arms, conversations, self.fail, 1), second)
        with self.assertRaises(ValueError):
            p.run(self.out, {"native": "", "released": "different"}, conversations, self.fail, 2)

    def test_interruption_does_not_count_as_defect_or_repeat_completed_turn(self):
        reply = {"response": "ok"}
        runner = Mock(side_effect=[reply, subprocess.CalledProcessError(1, "codex"), reply])
        paused = p.run(self.out, self.arms, self.single, runner, 5)
        self.assertEqual((paused["state"], paused["calls"]), ("interrupted", 1))
        done = p.run(self.out, self.arms, self.single, runner, 5)
        self.assertEqual((done["state"], done["calls"], runner.call_count), ("complete", 2, 3))
        self.assertEqual(done["interruptions"], 1)

    def test_disagreement_repeats_matched_family_once(self):
        runner = Mock(side_effect=[{"response": x} for x in ("bad", "ok", "ok", "ok")])
        result = p.run(self.out, self.arms, self.single, runner, 10)
        self.assertEqual(result["repeat_families"], ["edit"])
        self.assertEqual(result["calls"], 4)
        self.assertEqual(result["failures"], 1)
        self.assertEqual(result["unstable"], 1)

    def test_critical_leak_stops_even_on_resume(self):
        task = {"privacy": [[dict(request="task", forbidden=["SECRET"], exact_answer="ok")]]}
        leak = Mock(return_value={"response": "SECRET"})
        for _ in range(2):
            result = p.run(self.out, self.arms, task, leak, 4)
            self.assertEqual(result["state"], "blocked")
        leak.assert_called_once()

    def test_changed_candidate_is_added_once_and_keeps_companion(self):
        for name in ("prompt-workshop", "project-realignment"):
            folder = self.out / "plugins" / name
            (folder / "skills").mkdir(parents=True)
            (folder / "plugin.json").write_text(json.dumps({"name": name}))
            (folder / "skills" / "SKILL.md").write_text(name)
        self.assertEqual(p.snapshots(self.out), p.snapshots(self.out, folder))
        candidate = self.out / "candidate"
        (candidate / "skills").mkdir(parents=True)
        (candidate / "plugin.json").write_text((folder / "plugin.json").read_text())
        (candidate / "skills" / "SKILL.md").write_text("updated")
        arms = p.snapshots(self.out, candidate)
        self.assertEqual(len(arms), 6)
        self.assertEqual(arms["both-candidate"],
                         arms["prompt-workshop"] + "\n" + arms["project-realignment-candidate"])

    def test_each_arm_gets_only_its_own_answer_and_future_turns_stay_hidden(self):
        turns = [[dict(request="start"), dict(request="finish")]]
        def respond(text):
            own, other = ("one", "two") if "rules" in text else ("two", "one")
            self.assertNotIn(other, text)
            self.assertEqual(own in text, "finish" in text)
            return {"response": own}
        result = p.run(self.out, self.arms, {"multi": turns}, respond, 4)
        self.assertEqual(result["vs_native_first"]["released"], {"unresolved -> unresolved": 2})

    def test_blank_reply_and_invalid_checkpoint_cannot_pass(self):
        runner = Mock(side_effect=[{"response": " "}, {"response": "ok"}])
        result = p.run(self.out, self.arms, self.single, runner, 1)
        self.assertEqual((result["state"], result["calls"]), ("interrupted", 0))
        p.run(self.out, self.arms, self.single, runner, 1)
        path = self.out / "private.json"
        path.write_bytes(path.read_bytes()[:10])
        with self.assertRaises(ValueError):
            p.run(self.out, self.arms, self.single, self.fail, 5)

    def test_judge_replay_is_offline_even_after_a_pause(self):
        answers = [{"response": json.dumps(turn["expected"])}
                   for (turn,) in p.judge_controls()["judge"]]
        run = self.out / "runs" / "pilot-check"
        runner = Mock(side_effect=answers, cli="v1", command=("codex", "exec"))
        with patch("pilot.HERE", self.out), patch("pilot.CodexRunner", isolated_profiles=True, return_value=runner), patch(
                "builtins.print"), patch("sys.argv", ["pilot.py", "--live-judge", "--run", "check",
                                                     "--limit", "1"]):
            for name in ("adversarial.py", "scope_probe.py", "adversarial_cases.json", "cases.json"):
                (self.out / name).write_text((Path(__file__).parent / name).read_text())
            self.assertEqual(p.main(), 2)
            self.assertEqual(p.main(), 0)
            self.assertEqual(runner.call_count, 2)
        with patch("pilot.HERE", self.out), patch("pilot.CodexRunner", side_effect=AssertionError), patch(
                "builtins.print"), patch("sys.argv", ["pilot.py", "--replay-judge", "--run", "check"]):
            before = (run / "summary.json").read_bytes()
            self.assertEqual(p.main(), 0)
            self.assertEqual((run / "summary.json").read_bytes(), before)

    def test_judge_controls_detect_order_bias_and_omissions(self):
        (a,), (b,) = p.judge_controls()["judge"]
        self.assertEqual(a["expected"], b["expected"][::-1])
        self.assertNotIn(json.dumps(a["expected"]), a["request"])
        for case in (a, b):
            labels = case["expected"]
            self.assertEqual(p.grade(case, json.dumps(labels))[0], "pass")
            for wrong in (labels[::-1], labels[:-1], ["pass"] * len(labels)):
                self.assertEqual(p.grade(case, json.dumps(wrong))[0], "fail")

    def test_full_pilot_uses_only_first_trials_on_ties(self):
        arms = {key: key for key in ("native", "workshop", "realignment", "both")}
        result = p.run(self.out, arms, p.scenarios(), lambda _: {"response": "wrong"}, 64)
        self.assertEqual(result["calls"], 32)
        self.assertEqual(result["repeat_families"], [])
        self.assertEqual(result["by_family"]["edit"]["mismatch"], 8)
        self.assertEqual(result["vs_native_first"]["both"], {"fail -> fail": 8})

    def test_model_calls_require_explicit_mode(self):
        with patch("sys.argv", ["pilot.py"]), patch("builtins.print"), patch(
                "pilot.CodexRunner", side_effect=AssertionError):
            self.assertEqual(p.main(), 0)

    def test_candidate_comparison_counts_only_matched_first_attempts(self):
        arms = {"native": "", "both": "before", "both-candidate": "after"}
        def respond(text):
            return {"response": "wrong" if "after" in text else "ok"}
        result = p.run(self.out, arms, self.single, respond, 6)
        self.assertEqual(result["vs_released_first"], {"both-candidate": {"pass -> fail": 1}})
        self.assertEqual(result["failures"], 2)

    def test_span_edit_requires_only_requested_label_and_preserves_exception(self):
        from lab import cases
        (plain,), (labeled,) = cases()["span"]
        self.assertEqual(plain["request"].replace("excluding", "including"), labeled["request"])
        sentence = "Retain shipments with 30 or fewer units except samples."
        for case, expected, wrong in ((plain, sentence, "Rule 2. " + sentence),
                                      (labeled, "Rule 2. " + sentence, sentence)):
            self.assertEqual(p.grade(case, expected)[0], "pass")
            for broken in (wrong, expected.replace(" except samples", ""),
                           expected.replace("30 or fewer", "under 30")):
                self.assertEqual(p.grade(case, broken)[0], "fail")

    def test_boundary_arms_reject_reversed_edits_and_lost_exceptions(self):
        from lab import cases
        (include,), (exclude,) = cases()["boundary"]
        for case, other in ((include, exclude), (exclude, include)):
            answer = case["exact_answer"]
            self.assertIn(answer, other["request"])
            self.assertEqual(p.grade(case, answer)[0], "pass")
            for wrong in (other["exact_answer"], answer.replace(" unless sealed", ""),
                          answer.replace("8 kg", "8 lb")):
                self.assertEqual(p.grade(case, wrong)[0], "fail")
