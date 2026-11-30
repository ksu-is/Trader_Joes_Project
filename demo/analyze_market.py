"""CLI for public, offline CSV trend and optional advanced-indicator reports."""

import argparse
import csv
import math
from datetime import date
from pathlib import Path

from demo.trend_analysis import classify_trend
from demo.advanced_indicators import advanced_analysis


def load_closes(path):
    closes = []
    last_day = None
    with Path(path).open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if not {"date", "close"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV needs date and close columns")
        for record in reader:
            day = date.fromisoformat(record["date"])
            if last_day is not None and day <= last_day:
                raise ValueError("Dates must be strictly increasing")
            last_day = day
            close = float(record["close"])
            if not math.isfinite(close) or close <= 0:
                raise ValueError("Closing prices must be finite and positive")
            closes.append(close)
    return closes


def main():
    parser = argparse.ArgumentParser(description="Offline educational market-trend demo")
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--short", type=int, default=3)
    parser.add_argument("--long", type=int, default=5)
    parser.add_argument("--volatility", type=int, default=3)
    parser.add_argument("--advanced", action="store_true", help="Add RSI, MACD, EMA and Bollinger Bands (35+ rows)")
    args = parser.parse_args()
    closes = load_closes(args.csv_path)
    result = classify_trend(closes, short_window=args.short,
                            long_window=args.long, volatility_window=args.volatility)
    if args.advanced:
        result.update(advanced_analysis(closes))
    for key, value in result.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")


if __name__ == "__main__":
    main()
