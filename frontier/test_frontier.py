"""Run with python -m unittest discover -s frontier -v from the repository root."""
import json
import unittest
from fractions import Fraction as F
from pathlib import Path

import frontier as f


class FrontierTests(unittest.TestCase):
    def test_return_budget_and_original_example(self):
        self.assertEqual(f.CHOICES, (3, 4, 5, 6, 7))
        for invalid in (1, 2, 8):
            with self.assertRaises(ValueError):
                f.cost(f.ORIGINAL, 0, invalid)
        for m in range(3):
            self.assertEqual([f.cost(f.ORIGINAL, m, d)[0] for d in f.CHOICES], [2, 2, 3, 3, 3])
        self.assertEqual(f.cost(f.ORIGINAL, 2, 4), (2, 0))
        self.assertEqual(f.cost(f.ORIGINAL, 2, 5), (3, 1))

    def test_hidden_and_visible_counts(self):
        self.assertEqual(f.highlights(0), [1, 1, 0, 3, 2, 3, 3, 5])
        self.assertEqual(f.highlights(1), [1, 1, 1, 2, 2, 3, 4, 4])
        self.assertEqual(f.highlights(1), f.highlights(2))
        self.assertEqual([f.cost(f.ORIGINAL, m, 7)[1] for m in range(3)], [1, 0, 1])

    def test_within_mask_weights(self):
        self.assertEqual(f.evaluate(f.ORIGINAL), {
            "most_marks": (F(26, 9), F(2, 3)),
            "uniform": (F(13, 5), F(8, 15)),
            "hindsight": (2, 0),
        })
        self.assertEqual(f.evaluate(f.ORIGINAL, (4, 5, 6, 7))["uniform"][0], F(11, 4))

    def test_move_one_miss(self):
        self.assertEqual(f.RELOCATED, (f.SEEDS.index(3), f.SEEDS.index(7)))
        # Mask 1 highlights all three relevant seeds. Only the second miss moves.
        for pair in (f.ORIGINAL, f.RELOCATED):
            self.assertTrue(all(i % 3 != 1 for i in pair))
        self.assertEqual(f.cost(f.RELOCATED, 1, 7), (2, 0))
        self.assertEqual(f.cost(f.RELOCATED, 1, 4), (3, 0))
        self.assertEqual(f.evaluate(f.RELOCATED), {
            "most_marks": (3 - F(7, 9), F(5, 9)),
            "uniform": (3 - F(2, 5), F(8, 15)),
            "hindsight": (2, F(1, 3)),
        })

    def test_same_support_different_weights(self):
        out = f.run()["two_miss_sensitivity"]["different_drafts_only"]
        self.assertEqual(out["seed_pairs"], 153 - (1 + 3 + 3 + 6 + 10))
        self.assertEqual(out["draft_pairs"], 15)
        # For a draft with k seeds, k*(18-k) different-draft pairs touch it.
        counts = [17, 32, 45, 45, 56]  # D3 to D7
        expected = {
            "most_marks": 3 - F(32 + 45 + 7 * 56, 9 * 130),
            "uniform": 3 - F(sum(counts), 5 * 130),
        }
        for rule, value in expected.items():
            self.assertEqual(F(out["equal_seed_pair_means"][rule]["approved_errors"]), value)
            self.assertEqual(F(out["equal_draft_pair_means"][rule]["approved_errors"]), 3 - F(5, 15))
        self.assertEqual(out["equal_draft_pair_means"]["most_marks"]["unhighlighted_misses_approved"], "47/81")
        self.assertEqual(out["equal_draft_pair_means"]["uniform"]["unhighlighted_misses_approved"], "5/9")

    def test_sensitivity_by_independent_count(self):
        # A missed D7 seed has return probability 7/9 vs 1/5 uniformly.
        # All pairs touching D7 win. Only pairs both on D8 tie.
        result = f.run()["two_miss_sensitivity"]
        self.assertEqual(result["pairs"], 153)
        self.assertEqual(result["most_marks_fewer_approved_errors"], 4 * 14 + 6)
        self.assertEqual(result["ties"], 5 * 4 // 2)
        self.assertEqual(result["most_marks_more_approved_errors"], 81)
        # A uniform pair includes each seed with probability 2/18.
        for policy, seeds_held in (("most_marks", F(11, 3)), ("uniform", F(13, 5))):
            estimate = result["equal_pair_means"][policy]["approved_errors"]
            self.assertEqual(F(estimate), 3 - seeds_held * F(2, 18))
        self.assertEqual(f.evaluate((9, 10))["most_marks"][0], F(13, 9))
        self.assertEqual(f.evaluate((16, 17))["hindsight"][0], 3)

    def test_archived_result(self):
        text = Path(__file__).with_name("results.json").read_text(encoding="utf-8")
        self.assertEqual(json.loads(text), f.run())


if __name__ == "__main__":
    unittest.main()
