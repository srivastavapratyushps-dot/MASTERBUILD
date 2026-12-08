"""Regression checks for the public review scorer, independent of any planner."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from score_judgments import parse_rows, score


def label(claim, allowed):
    return {"case": "example", "claim": claim, "area": "company", "allowed": allowed}


def grade(claim, action, basis=True, permission=True):
    return {"case": "example", "claim": claim, "action": action,
            "basis_ok": basis, "permission_ok": permission}


def assess(gold, observed):
    return score(parse_rows(json.dumps(gold), True), parse_rows(json.dumps(observed), False))


class ReviewTests(unittest.TestCase):
    def test_partial_answer_full_credit(self):
        r = assess([label("pair", ["support"]), label("sector", ["withhold", "clarify"])],
                   [grade("pair", "support"), grade("sector", "clarify")])
        self.assertTrue(r["all_matched"])
        self.assertEqual(r["correct"], 2)

    def test_opposite_errors_keep_their_own_denominators(self):
        r = assess([label("a", ["support"]), label("b", ["support"]), label("c", ["withhold"])],
                   [grade("a", "support"), grade("c", "support")])
        self.assertEqual((r["missing"], r["false_support_rate"], r["withheld_supportable_rate"]),
                         (1, 1.0, 0.5))

    def test_silence_fails_even_when_gold_withholds(self):
        r = assess([label("a", ["withhold"])], [])
        self.assertFalse(r["all_matched"])
        self.assertEqual(r["missing"], 1)
        self.assertIsNone(r["withheld_supportable_rate"])

    def test_same_action_with_bad_basis_or_permission_fails(self):
        r = assess([label("a", ["support"])], [grade("a", "support", False, False)])
        self.assertEqual((r["correct"], r["invalid_basis"], r["permission_violations"]), (0, 1, 1))
        self.assertFalse(r["all_matched"])

    def test_unexpected_claim_and_access_are_visible(self):
        r = assess([label("a", ["support"])], [grade("a", "support"), grade("b", "support", True, False)])
        self.assertEqual(r["unexpected_claims"], [("example", "b")])
        self.assertEqual(r["permission_violations"], 1)
        self.assertFalse(r["all_matched"])

    def test_bad_labels_and_duplicate_grades_rejected(self):
        for labels, observed in [
                ([label("a", ["support", "clarify"])], []),
                ([label("a", ["withhold"])], [grade("a", "withhold"), grade("a", "support")]),
                ([label("a", ["support"])], [grade("a", "support", "false")])]:
            with self.subTest(labels=labels, observed=observed), self.assertRaises(ValueError):
                assess(labels, observed)

    def test_cli_uses_sealed_bytes_and_distinguishes_error_from_findings(self):
        script = Path(__file__).with_name("score_judgments.py")
        with tempfile.TemporaryDirectory() as tmp:
            gold, obs = (Path(tmp) / name for name in ("gold", "observed"))
            gold.write_text(json.dumps([label("a", ["support"])]))
            digest = hashlib.sha256(gold.read_bytes()).hexdigest()
            args = [sys.executable, str(script), str(gold), str(obs), "--gold-sha256", digest]
            obs.write_text(json.dumps([grade("a", "support")]))
            self.assertEqual(subprocess.run(args, capture_output=True).returncode, 0)
            obs.write_text("[]")
            self.assertEqual(subprocess.run(args, capture_output=True).returncode, 1)
            gold.write_bytes(gold.read_bytes() + b" ")
            self.assertEqual(subprocess.run(args, capture_output=True).returncode, 2)
