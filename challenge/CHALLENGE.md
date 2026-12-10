# The challenge: call the autumn peak

## The business
A UK-based online retailer sells unique all-occasion giftware. Many customers are wholesalers. About 85% of revenue is from the UK, the rest from 40+ countries. You have its sales from December 2009 to **28 August 2011**.

## The question
The leadership team must commit to stock, staffing and cash for the busiest part of the year. They ask:

> **How much net revenue will we make in the 13 weeks from 29 August to 27 November 2011, week by week, and how sure are we?**

## What the class delivers (in 60 minutes)
1. **One forecast**: `submissions/final_forecast.csv`, 13 weekly rows, columns `week_start,p10,p50,p90`.
2. **One slide** that a CEO understands in 30 seconds: the number, the range, why, the risks, the recommendation.
3. **A 3-minute pitch** of that slide.

## How it is scored (at the reveal)
The real numbers for those 13 weeks are revealed at the end.
- **Accuracy**: WAPE = total absolute weekly error / total actual revenue (lower is better).
- **Honesty of the range**: share of weeks where the actual falls between your P10 and P90 (80% is ideal; 100% with a huge range is not a win).
- **The slide**: clear message, every claim backed by the data, risks stated, a decision asked for.

## What makes this hard (and interesting)
- The forecast window is the **seasonal peak**, which looks nothing like the summer you just observed.
- There is only **one** previous peak in the data (autumn 2010), so you cannot backtest a peak season. How do you size the uncertainty then?
- A few large wholesale orders can move a whole week.

## Rules
Use only the files in `data/`. Do not look up the original dataset. Your AI agent knows the rules (see `AGENTS.md`).
