"""Report observed JMeter request count, error ratio and nearest-rank P95."""

import argparse
import csv
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?", default=Path("performance/results.jtl"))
    args = parser.parse_args()
    with args.results.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(f"No JMeter results found in {args.results}")
    failures = sum(row["success"].lower() != "true" for row in rows)
    times = sorted(int(row["elapsed"]) for row in rows)
    p95 = times[math.ceil(0.95 * len(times)) - 1]
    rate = failures / len(rows)
    print(f"Requests: {len(rows)}; failures: {failures}; error rate: {rate:.2%}; P95: {p95} ms")
    if rate > 0.01 or p95 > 500:
        raise SystemExit("Performance thresholds failed (error rate <= 1%, P95 <= 500 ms).")


if __name__ == "__main__":
    main()
