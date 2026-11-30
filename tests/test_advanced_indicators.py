"""Regression tests for standard advanced indicator definitions and edge cases."""
import unittest

from demo.advanced_indicators import (
    advanced_analysis, bollinger_bands, exponential_moving_average, macd, rsi,
)


class AdvancedIndicatorTests(unittest.TestCase):
    def test_ema_constant_series(self):
        self.assertAlmostEqual(exponential_moving_average([100]*30, 12), 100)

    def test_ema_seed_and_update(self):
        # EMA(3) starts at 2, then weights next close 4 at 0.5 -> 3
        self.assertAlmostEqual(exponential_moving_average([1, 2, 3, 4], 3), 3)

    def test_rsi_strictly_rising_and_falling(self):
        self.assertEqual(rsi(list(range(1, 17))), 100)
        self.assertEqual(rsi(list(range(17, 1, -1))), 0)

    def test_rsi_constant(self):
        self.assertEqual(rsi([100]*16), 50)

    def test_bollinger_constant(self):
        self.assertEqual(bollinger_bands([100]*20),
                         {"lower": 100, "middle": 100, "upper": 100})

    def test_bollinger_known_population_deviation(self):
        bands = bollinger_bands([1, 2, 3, 4], window=4, num_std=2)
        self.assertAlmostEqual(bands["middle"], 2.5)
        self.assertAlmostEqual(bands["upper"], 2.5 + 2*(1.25**0.5))

    def test_macd_constant_series(self):
        result = macd([100]*40)
        self.assertTrue(all(abs(v) < 1e-10 for v in result.values()))

    def test_macd_rising_series(self):
        self.assertGreater(macd(list(range(1, 50)))["macd"], 0)

    def test_macd_requires_signal_history(self):
        with self.assertRaises(ValueError):
            macd([100]*33)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            rsi([100]*14)
        with self.assertRaises(ValueError):
            macd([100]*40, fast=26, slow=12)
        with self.assertRaises(ValueError):
            bollinger_bands([100]*30, num_std=0)
        with self.assertRaises(ValueError):
            exponential_moving_average([100, float("nan")], 2)

    def test_report_fields(self):
        result = advanced_analysis([100 + i*0.1 for i in range(45)])
        self.assertIn(result["rsi_condition"], {"LOW", "NEUTRAL", "HIGH"})
        self.assertIn(result["macd_direction"], {"POSITIVE", "NEGATIVE", "NEUTRAL"})
        self.assertIn(result["band_position"], {"ABOVE_UPPER", "BELOW_LOWER", "WITHIN_BANDS"})


if __name__ == "__main__":
    unittest.main()
