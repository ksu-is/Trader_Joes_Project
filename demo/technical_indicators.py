"""Dependency-free, educational technical indicators on closing prices."""

import math
import statistics


def _prices(closes):
    values = list(closes)
    if not values or any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
        for value in values
    ):
        raise ValueError("Closing prices must be nonempty, finite, positive numbers")
    return values


def _window(window):
    if isinstance(window, bool) or not isinstance(window, int) or window < 1:
        raise ValueError("Window must be a positive integer")


def simple_moving_average(closes, window):
    """Last simple moving average over `window` observations."""
    prices = _prices(closes)
    _window(window)
    if len(prices) < window:
        raise ValueError("Not enough observations for moving average")
    return sum(prices[-window:]) / window


def daily_returns(closes):
    """Daily simple returns as decimals (e.g. 0.05 represents 5%)."""
    prices = _prices(closes)
    return [(today / yesterday) - 1 for yesterday, today in zip(prices, prices[1:])]


def daily_volatility(closes, window):
    """Population standard deviation of the last `window` daily returns.

    This is unannualized historical volatility in decimal units, not a forecast.
    """
    prices = _prices(closes)
    _window(window)
    if window < 2 or len(prices) < window + 1:
        raise ValueError("Volatility needs at least two returns and window + 1 prices")
    returns = daily_returns(prices)[-window:]
    return statistics.pstdev(returns)
