"""Score forecast submissions against the actuals (instructor use, at the reveal).

Usage:
    python scripts/score.py instructor/answer_key.csv submissions/*.csv

Metrics
    WAPE         sum |actual - p50| / sum actual over the 13 weeks (lower is better)
    Total error  13-week P50 total vs actual total
    Coverage     share of weeks where the actual fell between P10 and P90 (80% is "well calibrated")
"""
import sys
from pathlib import Path

import pandas as pd


def main(key_path: str, files: list) -> None:
    key = pd.read_csv(key_path, parse_dates=["week_start"])
    total = key.actual.sum()
    print(f"Actual 13-week net revenue: {total:,.0f}\n")
    rows = []
    for f in files:
        sub = pd.read_csv(f, parse_dates=["week_start"])
        m = key.merge(sub, on="week_start", how="left")
        if m.p50.isna().any():
            print(f"{f}: missing weeks {list(m.loc[m.p50.isna(), 'week_start'].dt.date)}")
            continue
        wape = (m.actual - m.p50).abs().sum() / total
        cov = ((m.actual >= m.get("p10", m.p50)) & (m.actual <= m.get("p90", m.p50))).mean()
        rows.append((f"{Path(f).parent.name}/{Path(f).name}", wape, m.p50.sum() / total - 1, cov))
    rows.sort(key=lambda r: r[1])
    print(f"{'submission':<36}{'WAPE':>8}{'total error':>14}{'P10-P90 coverage':>19}")
    for name, w, e, c in rows:
        print(f"{name:<36}{w:>8.1%}{e:>+14.1%}{c:>19.0%}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
