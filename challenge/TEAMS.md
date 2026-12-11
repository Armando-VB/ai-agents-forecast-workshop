# Teams, roles and timeline

Five teams, 3-6 people each, one AI agent per team (or per person, any vendor). Every team writes only in `team_outputs/<team>/` and shares it by pull request from its fork (see "Sharing work" in `AGENTS.md`); PRs limited to one team folder are merged within a couple of minutes. Each team ends with a `HANDOFF.md` (see `skills/team-handoff`).

## Timeline (60 min)
| Time | What happens |
|---|---|
| 0:00-0:08 | Briefing, form teams, clone the repo, open your agent in the repo folder |
| 0:08-0:30 | Team work, round 1 |
| **0:30** | **Checkpoint**: teams A-D open a PR with a first `HANDOFF.md`. Team E starts drafting the slide |
| 0:30-0:42 | Round 2: improve, cross-check other teams' numbers |
| **0:42** | **Final handoffs** (PRs). Team E pulls from upstream and assembles the final forecast and slide |
| 0:42-0:50 | Team E rehearses; others review the slide for unsupported claims |
| 0:50-1:00 | Pitch, reveal of the actuals, scoring, debrief |

## Team A: Data Detectives (the facts)
Goal: the 5-7 facts that explain this business's sales, for everyone else to use.
- Run the `sales-data-profile` skill; then dig into what it cannot see: new vs returning customers, top products before the 2010 peak, big one-off orders, country trends.
- Answer: how big was last year's peak vs a normal quarter? Is the business growing? What changed from 2010 to 2011?
- Deliver: `team_outputs/team-a/HANDOFF.md` with facts (each with its number and how you got it), a chart if useful.

## Team B: Baseline Builders (the simple, defensible forecast)
Goal: a forecast a CFO can recompute on a napkin.
- Use the `sales-forecast` skill with `seasonal_naive` and `seasonal_growth`. Agree on how to measure year-over-year growth (which weeks? net or gross?).
- Deliver: `team_outputs/team-b/forecast.csv` + `HANDOFF.md` with the method in two sentences and the backtest error.

## Team C: Model Makers (the statistical forecast)
Goal: beat Team B's backtest without losing explainability.
- Start from `--method all`. Try something better: e.g. forecast UK and international separately, model orders x average order value, adjust for the Christmas closure, or tune the regression.
- Deliver: `team_outputs/team-c/forecast.csv` + `HANDOFF.md` with the backtest table vs Team B.

## Team D: Risk & Scenarios (the range)
Goal: an honest P10-P90 range and the risks behind it.
- Backtests only cover the off-season. Use the 2010 peak to judge whether the range is wide enough: how much did peak weeks differ from the weeks before?
- Build 2-3 named scenarios (e.g. "repeat of 2010", "wholesale customers pull back", "strong international") and size each.
- Deliver: `team_outputs/team-d/HANDOFF.md` with the recommended P10/P90 adjustment and the top risks.

## Team E: Storytellers (the slide and the pitch)
Goal: one slide and a 3-minute pitch for the CEO.
- Before 0:30: draft the storyline and `slide_content.json` with placeholders (use the `forecast-slide` skill).
- After 0:42: combine B and C (e.g. average), widen with D's range, write `team_outputs/team-e/final_forecast.csv`, render the slide into `team_outputs/team-e/`.
- Check every claim against a team's HANDOFF. Pick the presenter.

## If you finish early
Forecast December 2011 too, or write down what extra data you would ask the company for and why.
