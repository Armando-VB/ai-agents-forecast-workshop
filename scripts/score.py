"""Score forecast submissions against the actuals and say whether each met the challenge.

Usage (instructor, at the reveal):
    python scripts/score.py instructor/answer_key.csv team_outputs/team-e/final_forecast.csv team_outputs/*/forecast.csv

Acceptance range (also in challenge/CHALLENGE.md)
    MET when all three hold:
      1. Total      13-week P50 total within +/-10% of the actual total
      2. Accuracy   WAPE <= 20%   (sum |actual - p50| / sum actual, weekly)
      3. Range      actual inside P10-P90 in at least 8 of 13 weeks,
                    with an average range width (P90 - P10) / P50 of at most 70%
    EXCELLENT when, in addition: total within +/-5%, WAPE <= 15%, and 9-12 of 13 weeks inside the range
"""
import sys
from pathlib import Path

import pandas as pd

TOTAL_OK, TOTAL_EXC = 0.10, 0.05
WAPE_OK, WAPE_EXC = 0.20, 0.15
COVER_OK, COVER_EXC, WIDTH_MAX = 8, (9, 12), 0.70


def verdict(total_err: float, wape: float, inside: int, width: float) -> str:
    met = abs(total_err) <= TOTAL_OK and wape <= WAPE_OK and inside >= COVER_OK and width <= WIDTH_MAX
    if not met:
        return "NOT MET"
    exc = abs(total_err) <= TOTAL_EXC and wape <= WAPE_EXC and COVER_EXC[0] <= inside <= COVER_EXC[1]
    return "EXCELLENT" if exc else "MET"


def main(key_path: str, files: list) -> None:
    key = pd.read_csv(key_path, parse_dates=["week_start"])
    total = key.actual.sum()
    print(f"Actual 13-week net revenue: {total:,.0f}")
    print(f"Accepted 13-week P50 total: {total * (1 - TOTAL_OK):,.0f} to {total * (1 + TOTAL_OK):,.0f}\n")
    rows = []
    for f in files:
        sub = pd.read_csv(f, parse_dates=["week_start"])
        m = key.merge(sub, on="week_start", how="left")
        if m.p50.isna().any():
            print(f"{f}: missing weeks {list(m.loc[m.p50.isna(), 'week_start'].dt.date)}")
            continue
        p10, p90 = m.get("p10", m.p50), m.get("p90", m.p50)
        wape = (m.actual - m.p50).abs().sum() / total
        err = m.p50.sum() / total - 1
        inside = int(((m.actual >= p10) & (m.actual <= p90)).sum())
        width = float(((p90 - p10) / m.p50).mean())
        rows.append((f"{Path(f).parent.name}/{Path(f).name}", err, wape, inside, width, verdict(err, wape, inside, width)))
    rows.sort(key=lambda r: r[2])
    print(f"{'submission':<36}{'total error':>12}{'WAPE':>8}{'weeks in range':>16}{'range width':>13}  verdict")
    for name, e, w, c, wd, v in rows:
        print(f"{name:<36}{e:>+12.1%}{w:>8.1%}{f'{c}/13':>16}{wd:>13.0%}  {v}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
