"""Run matching synthetic cases against public and LOCAL private calculations.

Usage from the PUBLIC project root:
    python tools/compare_private_indicators.py --private-indicators "C:/.../Indicators.py"

The private module is imported from the local file; its source is not copied,
printed, or uploaded. No broker code is imported by the public modules.
"""

import argparse
import importlib.util
import math
from pathlib import Path
import sys

from demo.advanced_indicators import exponential_moving_average, macd, rsi


def synthetic_cases():
    return {
        "mixed": [100.0 + i * 0.17 + (i % 7 - 3) * 0.62 for i in range(70)],
        "flat": [100.0] * 70,
        "rising": [90.0 + i * 0.5 for i in range(70)],
        "falling": [125.0 - i * 0.5 for i in range(70)],
    }


def compare(private, tolerance=1e-9):
    mismatches = []
    checks = 0
    for label, closes in synthetic_cases().items():
        pairs = {
            "EMA12": (exponential_moving_average(closes, 12), private.calculate_ema(closes, 12)),
            "EMA26": (exponential_moving_average(closes, 26), private.calculate_ema(closes, 26)),
            "RSI14": (rsi(closes, 14), private.calculate_rsi(closes, 14)),
        }
        public_macd = macd(closes)
        private_macd = private.calculate_macd(closes)
        for field in ("macd", "signal", "histogram"):
            pairs[f"MACD.{field}"] = (public_macd[field], private_macd[field])
        for indicator, (expected, observed) in pairs.items():
            checks += 1
            if observed is None or not math.isclose(expected, observed, rel_tol=tolerance, abs_tol=tolerance):
                mismatches.append({"case": label, "indicator": indicator,
                                   "public": expected, "private": observed})
    return {"checks": checks, "mismatches": mismatches, "passed": not mismatches}


def load_private_indicators(path):
    path = Path(path).expanduser().resolve(strict=True)
    if path.name.lower() != "indicators.py":
        raise ValueError("Provide the private project's Indicators.py file")
    spec = importlib.util.spec_from_file_location("trader_joes_local_private_indicators", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private-indicators", required=True, type=Path)
    args = parser.parse_args(argv)
    private = load_private_indicators(args.private_indicators)
    result = compare(private)
    print(f"Indicator parity checks: {result['checks']}")
    for mismatch in result["mismatches"]:
        print("MISMATCH: {case} {indicator} public={public} private={private}".format(**mismatch))
    if result["passed"]:
        print("PASS: public and private indicators agree on all synthetic cases")
        return 0
    print(f"FAIL: {len(result['mismatches'])} discrepancy/discrepancies found")
    return 1


if __name__ == "__main__":
    sys.exit(main())
