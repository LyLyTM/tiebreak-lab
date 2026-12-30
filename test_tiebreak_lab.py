import unittest
from fractions import Fraction

import tiebreak_lab as lab


class TestTiebreak(unittest.TestCase):
    def test_inflation(self):
        infl, excess = lab.false_alarm_inflation()
        self.assertEqual(infl, Fraction(100))
        self.assertEqual(excess, Fraction(99))

    def test_pa_gap(self):
        gap, rlo, rhi = lab.pa_gap()
        self.assertEqual(gap, Fraction(772, 10))
        self.assertAlmostEqual(float(rlo), 60.3846, places=3)
        self.assertAlmostEqual(float(rhi), 76.9231, places=3)

    def test_error_rates(self):
        perr, merr = lab.pa_error_rates()
        self.assertEqual(perr, Fraction(987, 10))
        self.assertEqual(merr, Fraction(215, 10))

    def test_smallest_denominator(self):
        self.assertEqual(lab.smallest_denominator(13), (1, 75))
        k, n = lab.smallest_denominator(785)
        self.assertEqual(round(1000 * k / n), 785)

    def test_up_to_toy(self):
        self.assertEqual(lab.up_to_mean_toy(), Fraction(109, 1000))

    def test_positional_distinct(self):
        r = lab.positional_ranks([0, 0, 1, 1])
        self.assertEqual(sorted(r), [1.0, 2.0, 3.0, 4.0])

    def test_midrank_ties(self):
        self.assertEqual(lab.midranks([0, 0, 1, 1]), [1.5, 1.5, 3.5, 3.5])

    def test_null_toy_positional_inflated(self):
        pos, mid = lab.null_toy()
        self.assertGreater(pos, mid)
        self.assertGreater(pos, 2.0)

    def test_reversal_invariance(self):
        rev = lab.reversal_toy()
        mb, ma = rev["midrank"]
        pb, pa = rev["positional"]
        self.assertAlmostEqual(mb, ma, places=6)
        self.assertGreater(abs(pa - pb), 0.01)

    def test_displacement_variance(self):
        self.assertEqual(lab.displacement_variance(2), Fraction(1, 4))
        self.assertEqual(lab.displacement_variance(100), Fraction(9999, 12))

    def test_eigenvalue_identity(self):
        ident = [[1.0 if a == b else 0.0 for b in range(4)] for a in range(4)]
        self.assertAlmostEqual(lab.largest_eigenvalue(ident), 1.0, places=6)


if __name__ == "__main__":
    unittest.main()
