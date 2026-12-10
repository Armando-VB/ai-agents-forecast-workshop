"""Print a fact sheet about the training data: size, trend, seasonality, mix, anomalies.

Usage (from the repo root):
    python skills/sales-data-profile/scripts/profile_sales.py
    python skills/sales-data-profile/scripts/profile_sales.py --chart team_outputs/team-a/weekly.png
"""
import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"


def money(x: float) -> str:
    return f"{x:,.0f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chart", help="optional path for a weekly revenue PNG")
    args = ap.parse_args()

    w = pd.read_csv(DATA / "weekly_sales.csv", parse_dates=["week_start"])
    m = pd.read_csv(DATA / "monthly_country_sales.csv")
    d = pd.read_csv(DATA / "daily_sales.csv", parse_dates=["date"])

    print("== Coverage ==")
    print(f"weeks: {len(w)}  ({w.week_start.min().date()} .. {w.week_start.max().date()}), "
          f"days with sales: {len(d)}, countries: {m.Country.nunique()}")

    print("\n== Monthly net revenue ==")
    d["month"] = d.date.dt.to_period("M")
    mon = d.groupby("month").net_revenue.sum()
    print(mon.map(money).to_string())

    print("\n== Year over year (same months) ==")
    a = mon["2010-03":"2010-08"].sum()
    b = mon["2011-03":"2011-08"].sum()
    print(f"Mar-Aug 2010: {money(a)}   Mar-Aug 2011: {money(b)}   change: {b / a - 1:+.1%}")
    peak = mon["2010-09":"2010-11"].sum()
    base = mon["2010-03":"2010-08"].mean() * 3
    print(f"Sep-Nov 2010 (last peak): {money(peak)} = {peak / base:.2f}x an average Mar-Aug quarter")

    print("\n== Mix ==")
    share_intl = w.intl_revenue.sum() / (w.uk_revenue.sum() + w.intl_revenue.sum())
    print(f"International share of gross revenue: {share_intl:.1%}")
    top = m.groupby("Country").revenue.sum().sort_values(ascending=False).head(6)
    print("Top countries:\n" + top.map(money).to_string())
    print(f"Returns as % of gross: {-w.returns.sum() / w.gross_revenue.sum():.1%}")

    print("\n== Drivers (weekly averages) ==")
    w["year"] = w.week_start.dt.year
    w["aov"] = w.gross_revenue / w.orders
    for label, sl in [("Mar-Aug 2010", ("2010-03-01", "2010-08-31")), ("Mar-Aug 2011", ("2011-03-01", "2011-08-31"))]:
        s = w[(w.week_start >= sl[0]) & (w.week_start <= sl[1])]
        print(f"{label}: orders/week {s.orders.mean():.0f}, customers/week {s.customers.mean():.0f}, "
              f"avg order value {s.aov.mean():,.0f}")

    print("\n== Anomalies to know about ==")
    low = w.nsmallest(4, "net_revenue")[["week_start", "net_revenue"]]
    print("Lowest weeks (holiday closures?):\n" + low.to_string(index=False))
    high = d.nlargest(3, "net_revenue")[["date", "net_revenue", "orders"]]
    print("Biggest days (check for one-off bulk orders):\n" + high.to_string(index=False))

    if args.chart:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(w.week_start, w.net_revenue, color="#2a6f97")
        ax.set_title("Weekly net revenue")
        ax.spines[["top", "right"]].set_visible(False)
        Path(args.chart).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(args.chart, dpi=150, bbox_inches="tight")
        print(f"\nchart -> {args.chart}")


if __name__ == "__main__":
    main()
