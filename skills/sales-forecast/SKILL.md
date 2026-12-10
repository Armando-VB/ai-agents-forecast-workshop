---
name: sales-forecast
description: Produce and backtest a 13-week weekly sales forecast with a P10/P50/P90 range using simple, explainable methods (recent average, seasonal naive, seasonal naive x YoY growth, trend+seasonality regression, ensemble). Use when a team needs a forecast file, wants to compare methods, or needs to justify a range.
---

# Sales forecast

## When to use
Teams B, C and D, and Team E when combining forecasts.

## How
```bash
# compare all methods on a backtest, write the ensemble
python skills/sales-forecast/scripts/forecast.py --method all --out team_outputs/<team>/forecast.csv

# one method
python skills/sales-forecast/scripts/forecast.py --method seasonal_growth --out team_outputs/<team>/forecast.csv

# other target column, other backtest origins
python skills/sales-forecast/scripts/forecast.py --target uk_revenue --backtest-origin 2011-04-24
```

| Method | Idea | Weakness |
|---|---|---|
| `recent_average` | flat average of the last 8 weeks | ignores the season entirely |
| `seasonal_naive` | same week last year | assumes no growth, copies last year's noise |
| `seasonal_growth` | same week last year x last-12-week YoY growth | growth estimate is noisy |
| `fourier` | log-linear regression: trend + yearly cycle | only one past peak to learn the shape from |
| `ensemble` | average of the two above | |

## Improving on it (Team C ideas)
Write your own script in `team_outputs/<team>/` (import or copy functions from `forecast.py`). Ideas: forecast UK and international separately and add them up; forecast orders x average order value; cap one-off outliers before fitting; weight recent weeks more.

## Reading the backtest
- **WAPE** = sum of absolute weekly errors / sum of actuals. Compare methods on the same origins.
- The backtests cover Mar-Aug 2011 only: the data does not reach back far enough to backtest a peak season. Say this when presenting the range.
- The P10/P90 band comes from the backtest's weekly percentage errors. Team D should judge whether it is wide enough for a peak.

## Combining forecasts (Team E)
Average the team P50s week by week; for the range, take the wider of the team bands unless Team D recommends otherwise. Keep 13 rows and the columns `week_start,p10,p50,p90`.

## Guardrails
- Never use data after 2011-08-28.
- Report the backtest next to every forecast. A forecast without an error estimate is not finished.
- Do not tune a method on the forecast window itself (you do not have it).
