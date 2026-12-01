"""Command-line entry point.

Usage:
    python -m riskreg data/sample_risk_register.csv
    python -m riskreg my_register.csv --out reports --as-of 2026-12-01
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

import pandas as pd

from .charts import heatmaps, rating_comparison
from .report import build_report, write_report
from .scoring import add_scores
from .validate import check_columns, validate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score, validate and report on a risk register CSV.")
    parser.add_argument("csv", type=Path, help="Path to the risk register CSV")
    parser.add_argument("--out", type=Path, default=Path("output"), help="Output folder (default: output)")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today(),
                        help="Report date YYYY-MM-DD, used for overdue checks (default: today)")
    args = parser.parse_args(argv)

    if not args.csv.exists():
        print(f"Error: file not found: {args.csv}", file=sys.stderr)
        return 1

    raw = pd.read_csv(args.csv, dtype={"risk_id": str})
    try:
        check_columns(raw)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    issues = validate(raw, args.as_of)
    blocking = [i for i in issues if i.check in {"Invalid rating"}]
    if blocking:
        print("Cannot score the register until these are fixed:", file=sys.stderr)
        for i in blocking:
            print(f"  {i.risk_id}: {i.detail}", file=sys.stderr)
        return 1

    df = add_scores(raw)
    out = args.out
    heatmaps(df, out / "heatmap.png")
    rating_comparison(df, out / "ratings.png")
    df.to_csv(out / "scored_risk_register.csv", index=False)
    report = write_report(build_report(df, issues, args.as_of, "heatmap.png", "ratings.png"),
                          out / "risk_report.md")

    errors = sum(i.severity == "Error" for i in issues)
    warnings = sum(i.severity == "Warning" for i in issues)
    print(f"Scored {len(df)} risks · {errors} error(s), {warnings} warning(s)")
    print(f"Report: {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
