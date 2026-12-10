# Data

Derived from the UCI **Online Retail II** dataset (CC BY 4.0, https://doi.org/10.24432/C5CG6D): all transactions of a UK-based, registered non-store online retailer selling unique all-occasion giftware. Many customers are wholesalers.

**Training period: 1 Dec 2009 to 28 Aug 2011.** The forecast period (29 Aug - 27 Nov 2011) is deliberately not included.

## Cleaning applied
- The original two yearly sheets overlap on 1-9 Dec 2010; the overlap is counted once.
- Removed non-product lines: postage, carriage, manual adjustments, bank and marketplace fees, gift vouchers, samples, test codes.
- Removed lines with price <= 0.
- Returns = cancelled invoices (Invoice starts with `C`) or negative quantity. They are kept, with negative revenue.
- Currency: GBP. Revenue = Quantity x Price.

## Files
### `weekly_sales.csv`, `daily_sales.csv`
One row per week (`week_start`, Monday) or per day (`date`). Days and weeks without trading (e.g. Christmas closure) have no row.

| Column | Meaning |
|---|---|
| `net_revenue` | **forecast target**: gross revenue + returns (returns are negative) |
| `gross_revenue` | revenue from sales lines |
| `returns` | revenue of returned lines (negative) |
| `orders` | distinct sales invoices |
| `customers` | distinct identified customers (some sales have no customer ID) |
| `units` | units sold |
| `uk_revenue`, `intl_revenue` | gross revenue from the UK and from all other countries |

Note: the first week (2009-11-30) starts on a Tuesday, so it is partial.

### `monthly_country_sales.csv`
`month`, `Country`, `revenue` (gross), `orders`, `customers`.

### `transactions_train.csv.gz`
Cleaned invoice lines: `Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country` (~809k rows). Read with `pd.read_csv("data/transactions_train.csv.gz")`.

## Rebuilding
`python scripts/prepare_data.py online_retail_II.xlsx` rebuilds these files from the original Excel file. (Instructor only: it can also build the answer key.)
