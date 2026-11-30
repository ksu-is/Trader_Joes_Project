"""Educational, close-only indicators; calculations do not create trade signals."""

import math
import statistics

from demo.technical_indicators import _prices, _window


def exponential_moving_average(closes, window):
    """Latest EMA; SMA-seeded at the first complete window."""
    prices = _prices(closes)
    _window(window)
    if len(prices) < window:
        raise ValueError("EMA requires at least window closing prices")
    result = sum(prices[:window]) / window
    alpha = 2 / (window + 1)
    for price in prices[window:]:
        result = alpha * price + (1 - alpha) * result
    return result


def rsi(closes, window=14):
    """Wilder's RSI (0-100), using smoothed average gains and losses."""
    prices = _prices(closes)
    _window(window)
    if len(prices) < window + 1:
        raise ValueError("RSI needs at least window + 1 prices")
    changes = [b - a for a, b in zip(prices, prices[1:])]
    gains = [max(change, 0) for change in changes]
    losses = [max(-change, 0) for change in changes]
    avg_gain = sum(gains[:window]) / window
    avg_loss = sum(losses[:window]) / window
    for gain, loss in zip(gains[window:], losses[window:]):
        avg_gain = (avg_gain * (window - 1) + gain) / window
        avg_loss = (avg_loss * (window - 1) + loss) / window
    if avg_gain == 0 and avg_loss == 0:
        return 50.0  # Convention: no momentum in either direction
    if avg_loss == 0:
        return 100.0
    if avg_gain == 0:
        return 0.0
    return 100 - 100 / (1 + avg_gain / avg_loss)


def bollinger_bands(closes, window=20, num_std=2.0):
    """Latest SMA-centered population-standard-deviation bands."""
    prices = _prices(closes)
    _window(window)
    if not math.isfinite(num_std) or num_std <= 0:
        raise ValueError("num_std must be positive and finite")
    if len(prices) < window:
        raise ValueError("Bollinger Bands need at least window prices")
    tail = prices[-window:]
    middle = statistics.mean(tail)
    deviation = statistics.pstdev(tail)
    return {"lower": middle - num_std * deviation,
            "middle": middle, "upper": middle + num_std * deviation}


def _ema_series(prices, window):
    if len(prices) < window:
        raise ValueError("Not enough history for EMA")
    result = [sum(prices[:window]) / window]
    alpha = 2 / (window + 1)
    for price in prices[window:]:
        result.append(alpha * price + (1 - alpha) * result[-1])
    return result


def macd(closes, fast=12, slow=26, signal=9):
    """Latest MACD, signal EMA and histogram using SMA-seeded EMAs."""
    prices = _prices(closes)
    for window in (fast, slow, signal):
        _window(window)
    if fast >= slow:
        raise ValueError("MACD fast window must be shorter than slow window")
    if len(prices) < slow + signal - 1:
        raise ValueError("Not enough history for MACD signal line")
    fast_series = _ema_series(prices, fast)
    slow_series = _ema_series(prices, slow)
    # Align series: slow begins at original index (slow-1).
    offset = slow - fast
    macd_series = [f - s for f, s in zip(fast_series[offset:], slow_series)]
    signal_series = _ema_series(macd_series, signal)
    line = macd_series[-1]
    signal_line = signal_series[-1]
    return {"macd": line, "signal": signal_line, "histogram": line - signal_line}


def advanced_analysis(closes):
    """A report of recent indicators; requires 35 closes for standard MACD."""
    prices = _prices(closes)
    bands = bollinger_bands(prices)
    momentum = macd(prices)
    current_rsi = rsi(prices)
    last = prices[-1]
    if last > bands["upper"]:
        band_position = "ABOVE_UPPER"
    elif last < bands["lower"]:
        band_position = "BELOW_LOWER"
    else:
        band_position = "WITHIN_BANDS"
    return {
        "ema_12": exponential_moving_average(prices, 12),
        "ema_26": exponential_moving_average(prices, 26),
        "rsi_14": current_rsi,
        "rsi_condition": "HIGH" if current_rsi >= 70 else "LOW" if current_rsi <= 30 else "NEUTRAL",
        "macd_line": momentum["macd"],
        "macd_signal": momentum["signal"],
        "macd_histogram": momentum["histogram"],
        "macd_direction": "POSITIVE" if momentum["histogram"] > 0 else "NEGATIVE" if momentum["histogram"] < 0 else "NEUTRAL",
        "bollinger_lower": bands["lower"],
        "bollinger_middle": bands["middle"],
        "bollinger_upper": bands["upper"],
        "band_position": band_position,
    }
