# AI Agents Workshop: Forecast the Holiday Peak

A 60-minute, hands-on workshop for MBA students. The class splits into teams, each team works with **its own AI agent** (Claude Code, Gemini CLI, ChatGPT Codex, Cursor, Copilot... any of them), and together the class produces **one sales forecast and one executive slide**.

The idea: an AI model on its own is a capable generalist. Add **context** (what we are doing and the rules) and **skills** (tested, reusable procedures), and it becomes a teammate that does the work the way your organization wants it done. This repo provides both.

## Join in 3 minutes: paste this into your agent
Open your AI agent (Claude Code, Gemini CLI, Codex, Cursor, or any agent that can run code), replace `__` with your team letter, and paste:

```text
Join our class workshop. Fork and clone https://github.com/Armando-VB/ai-agents-forecast-workshop (skip the clone if it is already open), install its requirements and read its agent instructions (AGENTS.md), including how we share work through pull requests.

I'm on Team __ (A to E). Read our team's brief, tell me in three lines what we deliver and by when, then run the first step and explain the result in plain English. Only ever change files in our team folder.
```

## How teams share work
You cannot push to this repo directly. Fork it, work on a branch, change files **only in your team folder** `team_outputs/team-x/`, and open a pull request to `main` titled `Team X: ...`. PRs that touch only one team folder are merged within a couple of minutes; then everyone runs `git pull upstream main` to see them. Your agent knows the exact steps (see "Sharing work" in [AGENTS.md](AGENTS.md)). No git? Fork on github.com, upload into your team folder in the fork, and open the pull request from the web.

## The challenge
A UK online giftware retailer has sales data up to **28 August 2011**. Forecast its weekly net revenue for the next **13 weeks** (the run-up to the holiday peak), with a range, and pitch it on one slide. The real numbers are revealed at the end.

Details: [challenge/CHALLENGE.md](challenge/CHALLENGE.md) · Teams and timeline: [challenge/TEAMS.md](challenge/TEAMS.md)

## Quick start (5 minutes)
1. **Get the repo**
   ```bash
   git clone https://github.com/Armando-VB/ai-agents-forecast-workshop.git
   cd ai-agents-forecast-workshop
   pip install -r requirements.txt
   ```
2. **Open your AI agent in this folder** (examples):
   - Claude Code: `claude`
   - Gemini CLI: `gemini`
   - OpenAI Codex CLI: `codex`
   - Cursor / VS Code with Copilot: open the folder and use the agent chat
3. **Say hello to your agent:**
   > I'm on team-b. Read AGENTS.md and our team's section in challenge/TEAMS.md, then tell me the plan for the next 20 minutes.

The agent reads [AGENTS.md](AGENTS.md) (the shared context) and the skills in [skills/](skills/). That is all the setup it needs.

### No local Python? Use Google Colab
Open a new notebook at colab.research.google.com and run:
```python
!git clone https://github.com/Armando-VB/ai-agents-forecast-workshop.git repo
%cd repo
!pip -q install -r requirements.txt
!python skills/sales-data-profile/scripts/profile_sales.py
```
Then ask any chat assistant to help you with the next step, pasting `AGENTS.md` and your team's section as context.

## What is in here
| Path | What |
|---|---|
| `AGENTS.md` | Context for every agent: the challenge, rules, skills, formats. `CLAUDE.md` and `GEMINI.md` point to it |
| `challenge/` | The brief, team roles and timeline, submission template |
| `data/` | Training data (to 28 Aug 2011) and data dictionary |
| `skills/` | Reusable agent skills: `sales-data-profile`, `sales-forecast`, `forecast-slide`, `team-handoff` |
| `team_outputs/<team>/` | Each team's working folder (Team E's also holds the final forecast and slide) |
| `docs/FACILITATOR.md` | Run sheet for the instructor |

## Skills
Skills follow the open [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md` (when and how to use it) plus scripts. They are linked into `.claude/skills`, `.agents/skills` and `.gemini/skills` so agents that auto-discover skills find them.

Going further: [sales-intelligence-skills](https://github.com/Armando-VB/sales-intelligence-skills) has 15 deeper commercial-analytics skills in the same format, including run-rate forecasting and executive sales briefs.

## Data and license
Data: Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The files in `data/` are cleaned and aggregated from it (see `data/README.md`).

Code and docs: MIT License (see `LICENSE`).
