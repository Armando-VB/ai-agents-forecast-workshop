# Facilitator run sheet

## Before the session
- [ ] Repo is public (or students have access). URL: https://github.com/Armando-VB/ai-agents-forecast-workshop
- [ ] Decide how teams share files:
  - **Simplest**: add students as collaborators (Settings > Collaborators) so they can push to `team_outputs/<team>/`.
  - **No write access**: students fork and open a pull request, or send files to you; you commit them.
- [ ] Build the answer key locally (never commit it; `instructor/` is git-ignored):
  ```bash
  python scripts/prepare_data.py online_retail_II.xlsx --with-key
  ```
  The Excel file comes from https://archive.ics.uci.edu/dataset/502/online+retail+ii
- [ ] Check that at least one machine per team has Python and an agent installed, or plan for Colab.
- [ ] Optional dry run: `python skills/sales-forecast/scripts/forecast.py --method all --out instructor/dry_run.csv`

## Framing (5 min)
1. A model alone: a strong generalist that does not know your business or your standards.
2. Add context (`AGENTS.md`): it knows the goal, the rules and who does what.
3. Add skills: it follows tested procedures instead of improvising, and every team's agent behaves the same way regardless of vendor.
4. Today's question: can a class of 5 agent-assisted teams produce a board-ready forecast in under an hour?

## During
- 0:30 checkpoint: check every team has a `HANDOFF.md`. Unblock Team E first.
- Watch for agents that try to download the original dataset: remind teams of the rule.
- 0:42: merge pull requests / uploads so Team E sees everything.

## Reveal and scoring
```bash
python scripts/score.py instructor/answer_key.csv submissions/final_forecast.csv team_outputs/*/forecast.csv
```
Prints the 13-week total error, WAPE, weeks inside the P10-P90 range, range width and a verdict (NOT MET / MET / EXCELLENT) for each file, using the acceptance range in `challenge/CHALLENGE.md`. Show the actuals on the chart: re-render the final slide or plot `instructor/answer_key.csv` over it.

## Debrief questions
- Where did the agent save you the most time? Where did you have to correct it?
- Which numbers on the slide would you defend in front of a CFO, and why?
- What made the agents of different vendors work together? (Shared context and skills, not the model.)
- What would you turn into a skill for your own job?
