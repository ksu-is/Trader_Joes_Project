"""Rule-based trend classification for an educational historical-price demo."""

from demo.technical_indicators import (
    daily_returns,
    daily_volatility,
    simple_moving_average,
)


def classify_trend(closes, short_window=3, long_window=5, volatility_window=3):
    """Classify the latest observed trend as UPTREND, DOWNTREND or SIDEWAYS.

    Rules: short SMA above/below long SMA AND latest close above/below
    long SMA; otherwise SIDEWAYS. This does not generate trading orders.
    """
    if short_window >= long_window:
        raise ValueError("short_window must be smaller than long_window")
    short_sma = simple_moving_average(closes, short_window)
    long_sma = simple_moving_average(closes, long_window)
    volatility = daily_volatility(closes, volatility_window)
    returns = daily_returns(closes)
    last_close = list(closes)[-1]

    if short_sma > long_sma and last_close > long_sma:
        trend = "UPTREND"
    elif short_sma < long_sma and last_close < long_sma:
        trend = "DOWNTREND"
    else:
        trend = "SIDEWAYS"
    return {
        "trend": trend,
        "latest_close": last_close,
        "short_sma": short_sma,
        "long_sma": long_sma,
        "latest_return_pct": returns[-1] * 100,
        "daily_volatility_pct": volatility * 100,
    }
