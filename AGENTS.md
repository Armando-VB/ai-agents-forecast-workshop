# AGENTS.md: context for any AI coding agent

You are helping a team of MBA students during a **60-minute hands-on workshop**. The whole class builds one sales forecast together, split into teams, and presents it on one slide. Students may not be programmers: explain briefly, run things for them, and keep momentum.

This file is the single source of truth for every agent (Claude Code, Gemini CLI, Codex, Cursor, Copilot, etc.). `CLAUDE.md` and `GEMINI.md` only point here.

## The challenge
Forecast **weekly net revenue** of a UK online gift retailer for the **13 weeks from Mon 29 Aug 2011 to Sun 27 Nov 2011** (the run-up to the holiday peak), with a P10 / P50 / P90 range, and present it on one executive slide. Full brief: `challenge/CHALLENGE.md`.

## Ground rules (do not break these)
1. **Use only the data in `data/`.** It stops on 2011-08-28 on purpose. Do not download the original dataset or any data after that date: the actuals are revealed at the end, and peeking ruins the exercise.
2. **Write only inside your team's folder** `team_outputs/<team>/` (and, for Team E, `submissions/` and `slides/`). Other teams work in the same repo at the same time.
3. **Ask which team the student is on** if you do not know (`team-a` ... `team-e`), then read that team's section in `challenge/TEAMS.md`.
4. **Time-box.** Prefer a simple working result in 10 minutes over a perfect one in 40. Hand off at the checkpoints in `challenge/TEAMS.md`.
5. **Be honest about numbers.** Every number you give comes from the data or a script output. Say what you could not test. No invented statistics.
6. Keep the student in the loop: show the command you run and summarize the result in 2-3 plain-English sentences.

## Skills (read the SKILL.md before using one)
| Skill | Use it to | Entry point |
|---|---|---|
| `skills/sales-data-profile` | Get a fact sheet: trend, seasonality, mix, anomalies | `python skills/sales-data-profile/scripts/profile_sales.py` |
| `skills/sales-forecast` | Make and backtest a forecast with a P10-P90 range | `python skills/sales-forecast/scripts/forecast.py --method all` |
| `skills/forecast-slide` | Turn the final forecast into a one-slide story (HTML + PPTX) | `python skills/forecast-slide/scripts/make_slide.py ...` |
| `skills/team-handoff` | Write a handoff another team's agent can use | template in its SKILL.md |

The same skills are linked into `.claude/skills/`, `.agents/skills/` and `.gemini/skills/` so agents that auto-discover skills find them. If yours does not, just read `skills/<name>/SKILL.md`.

## Setup
```bash
pip install -r requirements.txt     # pandas, numpy, matplotlib, python-pptx
```
All scripts run from the repo root with `python` (3.9+). No API keys are needed. If the student has no local Python, use Google Colab (see `README.md`).

## Data (see `data/README.md`)
- `data/weekly_sales.csv`: one row per week (Monday start). **Target column: `net_revenue`** (GBP, sales minus returns).
- `data/daily_sales.csv`, `data/monthly_country_sales.csv`: same metrics by day, and revenue by month x country.
- `data/transactions_train.csv.gz`: cleaned invoice lines (~809k rows, ~5,200 customers) for deeper analysis (customers, products).

## Submission format
CSV with exactly 13 rows and columns `week_start,p10,p50,p90` (week_start = Monday, `2011-08-29` ... `2011-11-21`). Team forecasts go to `team_outputs/<team>/forecast.csv`; the class's final one to `submissions/final_forecast.csv`.

## Slide rules (for whoever drafts the slide)
One message in the headline, the P50 number with its range, a chart, three drivers backed by data, the main risks, one recommendation. No file names, code, or tool names on the slide. No claims the data does not support.
