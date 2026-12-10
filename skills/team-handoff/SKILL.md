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
Commit and push only your own folder:
```bash
git add team_outputs/<team>
git commit -m "Team <X>: handoff"
git pull --rebase && git push
```
No git? Upload the files through the GitHub web page (Add file > Upload files) into your team folder, or send them to the instructor.
