---
name: forecast-slide
description: Turn a final sales forecast and the teams' findings into one executive slide (headline, P50 with range, chart, three drivers, risks, recommendation), rendered to HTML and PowerPoint. Use when drafting the storyline, writing slide text, or producing the final slide.
---

# Forecast slide

## Storyline (fill in this order)
1. **Headline**: one sentence with the number and what it means. Not a topic ("Q4 forecast") but a message ("Autumn sales should reach about X, close to last year's peak").
2. **The number**: P50 total for the 13 weeks and the P10-P90 range (the script computes them from the CSV).
3. **Chart**: actuals plus forecast band (generated).
4. **Three drivers**, each backed by a fact from a team HANDOFF.
5. **Risks**: what could push the actual out of the range, and what could not be tested.
6. **Recommendation**: the decision you want from the CEO.
7. **Method note** (one line, footer): method and where the range comes from.

## How
1. Copy `skills/forecast-slide/assets/slide_content.example.json` to `team_outputs/team-e/slide_content.json` and replace every `[...]`.
2. Render:
```bash
python skills/forecast-slide/scripts/make_slide.py \
  --forecast team_outputs/team-e/final_forecast.csv \
  --content team_outputs/team-e/slide_content.json \
  --out team_outputs/team-e/final_forecast_slide
```
3. Open `team_outputs/team-e/final_forecast_slide.html` in a browser (print to PDF if needed) or `.pptx` in PowerPoint / Google Slides / Keynote.

## Writing rules
- Plain business English, short lines. Drivers under ~12 words each.
- Every number on the slide must trace to a script output or a team HANDOFF. If you cannot trace it, cut it.
- No file names, code, column names or tool names on the slide.
- No inflated certainty: show the range, and say the peak could not be backtested.
- Round sensibly (GBP 3.4M, not GBP 3,385,451).
