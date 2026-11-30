"""Reusable, broker-independent historical OHLCV quality checks.

Never repairs, sorts, or drops suspect observations silently. Validation of
intraday gaps requires an explicit expected interval; exchange closures and
halts are not inferred by this module.
"""

from datetime import datetime, timedelta, timezone
import math


def _field(bar, name):
    return bar.get(name) if isinstance(bar, dict) else getattr(bar, name, None)


def _timestamp(value):
    if isinstance(value, str):
        value = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("timestamp must be a timezone-aware datetime or ISO 8601 string")
    return value.astimezone(timezone.utc)


def validate_historical_bars(
    bars, *, min_bars=1, expected_interval=None, as_of=None,
    max_age_seconds=None,
):
    """Return a structured validation result for dict or object OHLCV bars.

    ``expected_interval`` is a timedelta between adjacent observations; when
    supplied, an interval greater than expected is reported as a GAP. Use on
    session-contiguous data, not across normal overnight/weekend closures.
    ``as_of`` and ``max_age_seconds`` are optional for offline historical CSVs.
    """
    if isinstance(min_bars, bool) or not isinstance(min_bars, int) or min_bars < 1:
        raise ValueError("min_bars must be a positive integer")
    if expected_interval is not None and (
        not isinstance(expected_interval, timedelta)
        or expected_interval <= timedelta(0)
    ):
        raise ValueError("expected_interval must be a positive timedelta")
    if max_age_seconds is not None and (
        isinstance(max_age_seconds, bool)
        or not isinstance(max_age_seconds, (int, float))
        or not math.isfinite(max_age_seconds)
        or max_age_seconds < 0
    ):
        raise ValueError("max_age_seconds must be finite and nonnegative")
    if max_age_seconds is not None and as_of is None:
        raise ValueError("as_of is required for freshness validation")
    if as_of is not None:
        as_of = _timestamp(as_of)

    try:
        observations = list(bars) if bars is not None else []
    except TypeError:
        observations = []

    issues = []

    def problem(code, index, message):
        issues.append({"code": code, "index": index, "message": message})

    if len(observations) < min_bars:
        problem("INSUFFICIENT_HISTORY", None, f"Need {min_bars} bars, received {len(observations)}")

    previous_time = None
    latest_time = None
    for index, bar in enumerate(observations):
        try:
            stamp = _timestamp(_field(bar, "timestamp"))
        except (TypeError, ValueError, OverflowError) as exc:
            stamp = None
            problem("INVALID_TIMESTAMP", index, str(exc))
        if stamp is not None:
            if previous_time is not None:
                if stamp == previous_time:
                    problem("DUPLICATE_TIMESTAMP", index, "Timestamp duplicates the preceding bar")
                elif stamp < previous_time:
                    problem("OUT_OF_ORDER", index, "Timestamp precedes an earlier bar")
                elif expected_interval is not None and stamp - previous_time > expected_interval:
                    problem("GAP", index, "Spacing exceeds the expected interval; check session boundaries")
            previous_time = stamp
            latest_time = stamp

        prices = {}
        for field in ("open", "high", "low", "close"):
            raw = _field(bar, field)
            try:
                if isinstance(raw, (bool, str, bytes)) or raw is None:
                    raise ValueError("not a numeric price")
                value = float(raw)
                if not math.isfinite(value) or value <= 0:
                    raise ValueError("must be finite and positive")
                prices[field] = value
            except (ValueError, TypeError, OverflowError):
                problem("INVALID_PRICE", index, f"{field} must be a finite positive number")
        if len(prices) == 4 and not (
            prices["low"] <= prices["open"] <= prices["high"]
            and prices["low"] <= prices["close"] <= prices["high"]
        ):
            problem("INVALID_OHLC_RANGE", index, "Open and close must lie within low/high")

        raw_volume = _field(bar, "volume")
        try:
            if isinstance(raw_volume, (bool, str, bytes)) or raw_volume is None:
                raise ValueError("not numeric")
            volume = float(raw_volume)
            if not math.isfinite(volume) or volume < 0:
                raise ValueError("must be finite and nonnegative")
        except (ValueError, TypeError, OverflowError):
            problem("INVALID_VOLUME", index, "volume must be finite and nonnegative")

    if latest_time is not None and as_of is not None and max_age_seconds is not None:
        age = (as_of - latest_time).total_seconds()
        if age < 0:
            problem("FUTURE_TIMESTAMP", len(observations) - 1, "Newest bar is after as_of")
        elif age > max_age_seconds:
            problem("STALE_DATA", len(observations) - 1, "Newest bar exceeds age limit")

    return {"passed": not issues, "bars_checked": len(observations), "issues": issues}
