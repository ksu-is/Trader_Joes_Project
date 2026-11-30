"""Synthetic data tests; no network, credentials, or broker calls."""

import math
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

from demo.market_data_validation import validate_historical_bars

START = datetime(2026, 1, 5, 14, 30, tzinfo=timezone.utc)


def bar(n, **changes):
    result = dict(timestamp=START + timedelta(minutes=n), open=100.,
                  high=102., low=99., close=101., volume=1000.)
    result.update(changes)
    return result


def codes(result):
    return [issue["code"] for issue in result["issues"]]


class HistoricalOHLCVTests(unittest.TestCase):
    def test_valid_data(self):
        result = validate_historical_bars([bar(0), bar(1), bar(2)],
                                          min_bars=3, expected_interval=timedelta(minutes=1))
        self.assertTrue(result["passed"])
        self.assertEqual(result["bars_checked"], 3)

    def test_empty_and_too_short(self):
        self.assertIn("INSUFFICIENT_HISTORY", codes(validate_historical_bars([], min_bars=3)))
        self.assertIn("INSUFFICIENT_HISTORY", codes(validate_historical_bars([bar(0)], min_bars=3)))

    def test_every_historical_bar_is_checked(self):
        invalid = [bar(0), bar(1, low=105), bar(2)]
        self.assertIn("INVALID_OHLC_RANGE", codes(validate_historical_bars(invalid)))

    def test_missing_field(self):
        item = bar(0)
        del item["open"]
        self.assertIn("INVALID_PRICE", codes(validate_historical_bars([item])))

    def test_nonfinite(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.subTest(value=repr(value)):
                self.assertIn("INVALID_PRICE", codes(validate_historical_bars([bar(0, close=value)])))
                self.assertIn("INVALID_VOLUME", codes(validate_historical_bars([bar(0, volume=value)])))

    def test_price_and_volume_rules(self):
        self.assertIn("INVALID_PRICE", codes(validate_historical_bars([bar(0, close=0)])))
        self.assertIn("INVALID_VOLUME", codes(validate_historical_bars([bar(0, volume=-1)])))
        self.assertTrue(validate_historical_bars([bar(0, volume=0)])["passed"])

    def test_duplicate_and_nonchronological(self):
        self.assertIn("DUPLICATE_TIMESTAMP", codes(validate_historical_bars([bar(0), bar(0)])))
        self.assertIn("OUT_OF_ORDER", codes(validate_historical_bars([bar(2), bar(1)])))

    def test_gap_only_when_requested(self):
        observations = [bar(0), bar(4)]
        self.assertTrue(validate_historical_bars(observations)["passed"])
        self.assertIn("GAP", codes(validate_historical_bars(
            observations, expected_interval=timedelta(minutes=1))))

    def test_invalid_timestamp(self):
        self.assertIn("INVALID_TIMESTAMP", codes(validate_historical_bars(
            [bar(0, timestamp=datetime(2026, 1, 5))])))

    def test_stale_and_future(self):
        self.assertIn("STALE_DATA", codes(validate_historical_bars(
            [bar(0)], as_of=START + timedelta(minutes=3), max_age_seconds=120)))
        self.assertIn("FUTURE_TIMESTAMP", codes(validate_historical_bars(
            [bar(0)], as_of=START - timedelta(minutes=1), max_age_seconds=120)))

    def test_object_bars(self):
        self.assertTrue(validate_historical_bars([SimpleNamespace(**bar(0))])["passed"])

    def test_bad_configuration(self):
        with self.assertRaises(ValueError):
            validate_historical_bars([bar(0)], expected_interval=timedelta(0))
        with self.assertRaises(ValueError):
            validate_historical_bars([bar(0)], max_age_seconds=10)


if __name__ == "__main__":
    unittest.main()
