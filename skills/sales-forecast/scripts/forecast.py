"""Weekly sales forecast with simple, explainable methods and an honest backtest.

Examples (run from the repo root):
    python skills/sales-forecast/scripts/forecast.py --method all
    python skills/sales-forecast/scripts/forecast.py --method seasonal_growth --out team_outputs/team-b/forecast.csv
    python skills/sales-forecast/scripts/forecast.py --method ensemble --backtest-origin 2011-05-29

Methods
    recent_average   mean of the last 8 weeks, flat
    seasonal_naive   same week last year
    seasonal_growth  same week last year x recent year-over-year growth (last 12 weeks)
    fourier          log-linear regression: trend + yearly seasonality (Fourier terms)
    ensemble         average of seasonal_growth and fourier
    all              print a backtest table for every method, then write the ensemble

Output CSV columns: week_start, p10, p50, p90, method
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data" / "weekly_sales.csv"
CUTOFF = pd.Timestamp("2011-08-28")
HORIZON = 13
METHODS = ["recent_average", "seasonal_naive", "seasonal_growth", "fourier", "ensemble"]


def load(target: str) -> pd.Series:
    df = pd.read_csv(DATA, parse_dates=["week_start"])
    s = df.set_index("week_start")[target].asfreq("W-MON").fillna(0.0)
    # Drop the very first (partial) week; it starts mid-week.
    return s.iloc[1:]


def _last_year(history: pd.Series, dates: pd.DatetimeIndex) -> np.ndarray:
    ly = dates - pd.Timedelta(weeks=52)
    return history.reindex(ly).to_numpy()


def predict(history: pd.Series, method: str, horizon: int = HORIZON) -> pd.Series:
    start = history.index[-1] + pd.Timedelta(weeks=1)
    dates = pd.date_range(start, periods=horizon, freq="W-MON")
    if method == "recent_average":
        vals = np.repeat(history.iloc[-8:].mean(), horizon)
    elif method == "seasonal_naive":
        vals = _last_year(history, dates)
    elif method == "seasonal_growth":
        recent = history.iloc[-12:]
        prior = history.reindex(recent.index - pd.Timedelta(weeks=52))
        growth = recent.sum() / prior.sum()
        vals = _last_year(history, dates) * growth
    elif method == "fourier":
        vals = _fourier(history, dates)
    elif method == "ensemble":
        vals = (predict(history, "seasonal_growth", horizon).to_numpy()
                + predict(history, "fourier", horizon).to_numpy()) / 2
    else:
        raise ValueError(f"unknown method {method}")
    return pd.Series(vals, index=dates, name=method)


def _design(dates: pd.DatetimeIndex, t0: pd.Timestamp, k: int = 3) -> np.ndarray:
    t = (dates - t0).days.to_numpy() / 365.25
    cols = [np.ones_like(t), t]
    for i in range(1, k + 1):
        cols += [np.sin(2 * np.pi * i * t), np.cos(2 * np.pi * i * t)]
    xmas = ((dates.month == 12) & (dates.day >= 20)) | ((dates.month == 1) & (dates.day <= 3))
    cols.append(xmas.astype(float))
    return np.column_stack(cols)


def _fourier(history: pd.Series, dates: pd.DatetimeIndex) -> np.ndarray:
    h = history[history > 0]
    t0 = history.index[0]
    X, y = _design(h.index, t0), np.log(h.to_numpy())
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return np.exp(_design(dates, t0) @ beta)


def wape(actual: np.ndarray, pred: np.ndarray) -> float:
    return float(np.abs(actual - pred).sum() / np.abs(actual).sum())


def backtest(series: pd.Series, method: str, origins: list) -> dict:
    """Forecast 13 weeks from each origin using only data up to it; compare to what happened."""
    errs, pct = [], []
    for origin in origins:
        hist = series[:origin]
        actual = series[origin + pd.Timedelta(weeks=1):].iloc[:HORIZON]
        pred = predict(hist, method, len(actual))
        errs.append(wape(actual.to_numpy(), pred.to_numpy()))
        pct += list((actual.to_numpy() - pred.to_numpy()) / pred.to_numpy())
        total_bias = pred.sum() / actual.sum() - 1  # >0 means over-forecast
    return {"method": method, "wape": float(np.mean(errs)), "pct_errors": np.array(pct),
            "last_total_bias": total_bias}


def with_range(pred: pd.Series, pct_errors: np.ndarray) -> pd.DataFrame:
    lo, hi = np.quantile(pct_errors, [0.10, 0.90])
    return pd.DataFrame({"week_start": pred.index.date, "p10": (pred * (1 + lo)).round(0),
                         "p50": pred.round(0), "p90": (pred * (1 + hi)).round(0), "method": pred.name})


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--method", default="all", choices=METHODS + ["all"])
    ap.add_argument("--target", default="net_revenue", help="column of data/weekly_sales.csv")
    ap.add_argument("--backtest-origin", action="append",
                    help="YYYY-MM-DD (a Sunday or Monday-week end). Default: 2011-02-27 and 2011-05-29")
    ap.add_argument("--out", default=None,
                    help="where to save the forecast CSV, inside your team folder (team_outputs/<team>/...). "
                         "Omit to only print the results")
    args = ap.parse_args()

    series = load(args.target)
    series = series[:CUTOFF]
    origins = [pd.Timestamp(o) for o in (args.backtest_origin or ["2011-02-27", "2011-05-29"])]
    origins = [series.index[series.index <= o][-1] for o in origins]

    methods = METHODS if args.method == "all" else [args.method]
    results = [backtest(series, m, origins) for m in methods]
    print(f"Backtest: {len(origins)} origin(s) x {HORIZON} weeks, target={args.target}")
    print(f"{'method':<16} {'WAPE':>7} {'13-wk total bias, last origin (+ = over)':>42}")
    for r in results:
        print(f"{r['method']:<16} {r['wape']:>7.1%} {r['last_total_bias']:>+42.1%}")

    chosen = "ensemble" if args.method == "all" else args.method
    res = next(r for r in results if r["method"] == chosen)
    out = with_range(predict(series, chosen), res["pct_errors"])
    if args.out:
        dest = ROOT / args.out
        dest.parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(dest, index=False)
    last_year = np.nansum(_last_year(series, pd.DatetimeIndex(pd.to_datetime(out.week_start))))
    print(f"\nForecast ({chosen}) for {out.week_start.iloc[0]} .. {out.week_start.iloc[-1]}:")
    print(f"  13-week total P50 = {out.p50.sum():,.0f}  (P10 {out.p10.sum():,.0f} / P90 {out.p90.sum():,.0f})")
    print(f"  same 13 weeks last year = {last_year:,.0f}  -> {out.p50.sum() / last_year - 1:+.1%} YoY")
    print(f"  written to {dest.relative_to(ROOT)}" if args.out else "  not saved (add --out team_outputs/<team>/forecast.csv)")
    print("Note: the backtests cover Mar-Aug 2011, not a holiday peak; the data does not go back far enough "
          "to backtest a peak season. Say so when you present the range.")


if __name__ == "__main__":
    main()
