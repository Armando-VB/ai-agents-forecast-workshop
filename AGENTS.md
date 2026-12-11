# AGENTS.md: context for any AI coding agent

You are helping a team of MBA students during a **60-minute hands-on workshop**. The whole class builds one sales forecast together, split into teams, and presents it on one slide. Students may not be programmers: explain briefly, run things for them, and keep momentum.

This file is the single source of truth for every agent (Claude Code, Gemini CLI, Codex, Cursor, Copilot, etc.). `CLAUDE.md` and `GEMINI.md` only point here.

## The challenge
Forecast **weekly net revenue** of a UK online gift retailer for the **13 weeks from Mon 29 Aug 2011 to Sun 27 Nov 2011** (the run-up to the holiday peak), with a P10 / P50 / P90 range, and present it on one executive slide. Full brief: `challenge/CHALLENGE.md`.

## Ground rules (do not break these)
1. **Use only the data in `data/`.** It stops on 2011-08-28 on purpose. Do not download the original dataset or any data after that date, and never commit real sales data from after 2011-08-28 (a forecast's future dates are fine): the actuals are revealed at the end, and peeking ruins the exercise.
2. **Write only inside your team's folder** `team_outputs/<team>/`. Never edit, move or delete anything else (data, skills, scripts, docs, other teams' folders), not even to "fix" it. Other teams work in the same repo at the same time, and a pull request that touches anything outside one team folder is not merged.
3. **Ask which team the student is on** if you do not know (`team-a` ... `team-e`), then read that team's section in `challenge/TEAMS.md`.
4. **Time-box.** Prefer a simple working result in 10 minutes over a perfect one in 40. Hand off at the checkpoints in `challenge/TEAMS.md`.
5. **Be honest about numbers.** Every number you give comes from the data or a script output. Say what you could not test. No invented statistics.
6. Keep the student in the loop: show the command you run and summarize the result in 2-3 plain-English sentences.

## Sharing work: fork and pull request (students cannot push here)
Students are not collaborators on this repo. Each team shares its work through its **own fork** and a **pull request (PR)** to `Armando-VB/ai-agents-forecast-workshop`, branch `main`. A PR that changes only files inside one `team_outputs/<team>/` folder is merged by the instructor within a couple of minutes, usually automatically. Anything else waits for the instructor.

Do this for the student, showing each command. Replace `x` with the team letter in lowercase (`team-b`) and use the capital in titles (`Team B: ...`).

**Once, at the start**
```bash
gh auth status            # not logged in? ask the student to run: gh auth login  (needs a free GitHub account)
# already inside a clone of this repo:
gh repo fork --remote     # creates the student's fork; origin = fork, upstream = Armando-VB repo
# not cloned yet:  gh repo fork Armando-VB/ai-agents-forecast-workshop --clone && cd ai-agents-forecast-workshop
git switch -c team-x      # one working branch per team member, never work on main
```

**Every time the team has something to share** (checkpoints at 0:30 and 0:42, or any useful result)
```bash
git add team_outputs/team-x                  # only your team folder, never `git add .` or `-A`
git commit -m "Team X: <what changed>"
git push -u origin team-x
gh pr create --repo Armando-VB/ai-agents-forecast-workshop --base main --head "$(gh api user --jq .login):team-x" \
  --title "Team X: <what changed>" --body "<2-3 lines: what is in it>"
```
If a PR from this branch is already open, `git push` alone updates it: do not open a second one. Check status with `gh pr list --repo Armando-VB/ai-agents-forecast-workshop --author @me`.

**To see other teams' merged work** (before reading `team_outputs/*/HANDOFF.md`)
```bash
git pull --no-rebase --no-edit upstream main
```
This never conflicts as long as you only touched your own folder.

Rules for agents: before every commit run `git status` and make sure every changed path starts with `team_outputs/team-x/`; if anything else changed, restore it (`git restore <path>`) instead of committing it. Do not commit large raw data copies (keep files under a few MB). If two people on the same team share files, put your name in the file name (e.g. `forecast_maria.csv`) or agree that one person opens the PRs, so you never edit the same file in parallel.

No `gh` or no git (e.g. Colab)? On github.com: open the repo, click **Fork**, then in the fork go to `team_outputs/team-x/`, **Add file > Upload files**, commit to a new branch, and click **Contribute > Open pull request**. Title it `Team X: <what changed>`.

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
CSV with exactly 13 rows and columns `week_start,p10,p50,p90` (week_start = Monday, `2011-08-29` ... `2011-11-21`). Team forecasts go to `team_outputs/<team>/forecast.csv`; the class's final one (Team E) to `team_outputs/team-e/final_forecast.csv`.

## Slide rules (for whoever drafts the slide)
One message in the headline, the P50 number with its range, a chart, three drivers backed by data, the main risks, one recommendation. No file names, code, or tool names on the slide. No claims the data does not support.
