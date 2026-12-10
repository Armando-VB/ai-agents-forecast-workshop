---
name: sales-data-profile
description: Profile the workshop's retail sales data and return a fact sheet (coverage, monthly trend, year-over-year change, peak-season size, country mix, returns, order drivers, anomalies). Use at the start of any analysis, or when a student asks "what does the data say?".
---

# Sales data profile

## When to use
First step for any team, and the main tool of Team A. Use it before forecasting so the forecast is grounded in facts.

## How
```bash
python skills/sales-data-profile/scripts/profile_sales.py
python skills/sales-data-profile/scripts/profile_sales.py --chart team_outputs/<team>/weekly.png
```

Then go beyond the script with pandas on `data/transactions_train.csv.gz` (columns: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country). Invoices starting with `C` are returns. Useful cuts:
- new vs returning customers per month (first purchase date per CustomerID)
- top 10 products in Sep-Nov 2010 vs Mar-Aug 2011
- share of revenue from the top 20 customers (concentration risk)
- weeks with one unusually large invoice

## Output
Write facts as: **fact, number, how it was computed**. Example:
"Last year's Sep-Nov was 1.68x an average Mar-Aug quarter (monthly net revenue, `profile_sales.py`)."

## Guardrails
- Use only `data/`. Never fetch the original dataset (it contains the answer).
- Do not read causes into correlations: write "coincides with", not "caused by", unless you can show the mechanism.
- Flag partial periods (the first week starts on a Tuesday; late December has closure weeks).
