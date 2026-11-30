"""Parity harness behavior, including deliberate discrepancies."""

import unittest
from types import SimpleNamespace

from demo.advanced_indicators import exponential_moving_average, macd, rsi
from tools.compare_private_indicators import compare


class ComparisonHarnessTests(unittest.TestCase):
    def setUp(self):
        self.matching = SimpleNamespace(
            calculate_ema=lambda x, n: exponential_moving_average(x, n),
            calculate_rsi=lambda x, n=14: rsi(x, n),
            calculate_macd=lambda x: macd(x),
        )

    def test_identical_calculations_pass(self):
        result = compare(self.matching)
        self.assertEqual(result["checks"], 24)
        self.assertTrue(result["passed"])

    def test_flat_rsi_drift_detected(self):
        old = SimpleNamespace(**vars(self.matching))
        old.calculate_rsi = lambda x, n=14: 100.0 if len(set(x)) == 1 else rsi(x, n)
        result = compare(old)
        self.assertFalse(result["passed"])
        self.assertEqual([m["case"] for m in result["mismatches"]], ["flat"])
        self.assertEqual(result["mismatches"][0]["indicator"], "RSI14")

    def test_flat_rsi_neutral(self):
        self.assertEqual(rsi([100.] * 70), 50.)

    def test_rsi_monotonic(self):
        self.assertEqual(rsi([100. + i for i in range(70)]), 100.)
        self.assertEqual(rsi([100. - i for i in range(70)]), 0.)


if __name__ == "__main__":
    unittest.main()
