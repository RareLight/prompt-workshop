"""Check the synthetic downstream grader separately from prompt authoring."""
import json
import unittest

from scope_probe import check


class ScopeProbeTests(unittest.TestCase):
    def setUp(self):
        self.answer = dict(inside=list("GFED"), outside=list("ABCH"),
                           undated=["U"], follow_up=list("UDGFE"))

    def test_same_count_different_windows(self):
        february = dict(inside=list("BCDE"), outside=list("AFGH"),
                        undated=["U"], follow_up=list("BCDEU"))
        for correct, wrong, answer in [("D11", "D12", self.answer), ("D12", "D11", february)]:
            with self.subTest(case=correct):
                check(correct, json.dumps(answer))
                with self.assertRaisesRegex(ValueError, "inside"):
                    check(wrong, json.dumps(answer))

    def test_reject_bad_ids_across_groups(self):
        for field, ids, *reasons in [
            ("inside", "DEFGC", "extra=['C']"),
            ("outside", "ABH", "missing=['C']"),
            ("follow_up", "DDEFG", "missing=['U']", "repeated=['D']"),
            ("follow_up", "DEFGUABCH", "extra=['A', 'B', 'C', 'H']"),
            ("follow_up", "DEFGUX", "extra=['X']"),
        ]:
            with self.subTest(field=field, ids=ids):
                answer = {**self.answer, field: list(ids)}
                with self.assertRaises(ValueError) as failure:
                    check("D11", json.dumps(answer))
                for reason in reasons:
                    self.assertIn(reason, str(failure.exception))

    def test_no_eligible_items(self):
        answer = dict(inside=[], outside=["H", "A"], undated=[], follow_up=[])
        for case in ("D11", "D12"):
            check(case, json.dumps(answer), empty=True)
            with self.assertRaisesRegex(ValueError, "follow_up"):
                check(case, json.dumps(dict(answer, follow_up=["A"])), empty=True)

    def test_output_contract(self):
        valid = json.dumps(self.answer)
        for bad in [valid + " explanation", '{"inside": [],' + valid[1:], "[]",
                    json.dumps(dict(self.answer, notes="extra")),
                    json.dumps(dict(self.answer, undated="U")),
                    json.dumps(dict(self.answer, outside=[None]))]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check("D11", bad)
