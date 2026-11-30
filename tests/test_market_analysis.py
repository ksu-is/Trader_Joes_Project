"""Regression tests for the two Sprint 2 coding milestones."""

import unittest

from demo.technical_indicators import daily_returns, daily_volatility, simple_moving_average
from demo.trend_analysis import classify_trend


class IndicatorsTests(unittest.TestCase):
    def test_moving_average(self):
        self.assertAlmostEqual(simple_moving_average([1, 2, 3, 4, 5], 3), 4)

    def test_returns(self):
        for actual, expected in zip(daily_returns([100, 110, 99]), [0.1, -0.1]):
            self.assertAlmostEqual(actual, expected)

    def test_volatility_flat_prices(self):
        self.assertEqual(daily_volatility([100, 100, 100, 100], 3), 0)

    def test_invalid_prices(self):
        for values in ([0, 2], [float("nan"), 3], [-1, 3]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                simple_moving_average(values, 2)

    def test_insufficient_history(self):
        with self.assertRaises(ValueError):
            daily_volatility([100, 101], 2)


class TrendTests(unittest.TestCase):
    def test_uptrend(self):
        self.assertEqual(classify_trend([1, 2, 3, 4, 5])["trend"], "UPTREND")

    def test_downtrend(self):
        self.assertEqual(classify_trend([5, 4, 3, 2, 1])["trend"], "DOWNTREND")

    def test_sideways(self):
        self.assertEqual(classify_trend([5, 5, 5, 5, 5])["trend"], "SIDEWAYS")

    def test_window_order(self):
        with self.assertRaises(ValueError):
            classify_trend([1, 2, 3, 4, 5], short_window=5, long_window=3)


if __name__ == "__main__":
    unittest.main()
