# Facilitator run sheet

## Before the session
- [ ] Repo is public (or students have access). URL: https://github.com/Armando-VB/ai-agents-forecast-workshop
- [ ] Sharing: students fork and open pull requests (they are not collaborators). The workflow `.github/workflows/auto-merge-team-outputs.yml` merges a PR within about a minute when every changed file sits inside one `team_outputs/team-a..e/` folder; anything else gets a comment and waits for you.
  - Check Settings > Actions > General: Actions enabled, and "Workflow permissions" allows read and write. If fork runs wait for approval ("Approve and run" on the PR), approve them or relax "Fork pull request workflows from outside collaborators".
  - Backup: merge from the PR page (Merge pull request) if the workflow does not fire.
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
- 0:42: check that every team's PR is merged so Team E sees everything (`gh pr list --repo Armando-VB/ai-agents-forecast-workshop`). Any PR still open touches files outside a team folder: review it by hand.

## Reveal and scoring
```bash
python scripts/score.py instructor/answer_key.csv team_outputs/team-e/final_forecast.csv team_outputs/*/forecast.csv
```
Prints the 13-week total error, WAPE, weeks inside the P10-P90 range, range width and a verdict (NOT MET / MET / EXCELLENT) for each file, using the acceptance range in `challenge/CHALLENGE.md`. Show the actuals on the chart: re-render the final slide or plot `instructor/answer_key.csv` over it.

## Debrief questions
- Where did the agent save you the most time? Where did you have to correct it?
- Which numbers on the slide would you defend in front of a CFO, and why?
- What made the agents of different vendors work together? (Shared context and skills, not the model.)
- What would you turn into a skill for your own job?
