---
name: team-handoff
description: Write a short, structured HANDOFF.md so other teams (and their AI agents) can reuse a team's results without asking. Use at each checkpoint and at the end of a team's work, or when reading another team's results.
---

# Team handoff

Write `team_outputs/<team>/HANDOFF.md` with exactly these sections. Keep it under one page.

```markdown
# Team <X> handoff (<time>)

## Answer in one line
<the single most useful result>

## Key numbers
| What | Value | How computed |
|---|---|---|

## Files
- <path>: <what it is>

## Confidence and caveats
<what was not tested, known weaknesses>

## For Team E (slide)
<one driver or risk sentence they can paste>
```

## Reading other teams' handoffs
Read `team_outputs/*/HANDOFF.md`. Use their numbers as given, cite the team, and flag any number that conflicts with another team's instead of silently picking one.

## Sharing
Share through a pull request from your fork, as described in `AGENTS.md` ("Sharing work"):
```bash
git add team_outputs/<team>
git commit -m "Team <X>: handoff"
git push -u origin team-<x>        # then `gh pr create ...` if no PR is open yet
```
A PR that only touches your team folder is merged by the instructor within a couple of minutes, usually automatically. To read other teams' handoffs, first run `git pull --no-rebase --no-edit upstream main`.
No git? Fork on github.com, upload the files into your team folder in the fork, and open a pull request from the web page.
