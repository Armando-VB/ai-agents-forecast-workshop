"""Build the workshop datasets from the public UCI "Online Retail II" file.

Source: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5CG6D  (license: CC BY 4.0)

Usage:
    python scripts/prepare_data.py path/to/online_retail_II.xlsx

Writes TRAINING data only (everything up to and including CUTOFF) into data/.
The forecast period is hidden on purpose: do not build files past the cutoff.
"""
import sys
from pathlib import Path

import pandas as pd

CUTOFF = pd.Timestamp("2011-08-28 23:59:59")  # last day students may see (a Sunday)
OUT = Path(__file__).resolve().parents[1] / "data"

# Stock codes that are fees, postage or manual adjustments, not products.
NON_PRODUCT = {"POST", "DOT", "M", "m", "C2", "D", "S", "BANK CHARGES", "ADJUST",
               "ADJUST2", "AMAZONFEE", "PADS", "CRUK", "B", "TEST001", "TEST002"}


def load(xlsx: str) -> pd.DataFrame:
    sheets = pd.read_excel(xlsx, sheet_name=None, engine="openpyxl")
    first, second = list(sheets.values())
    # The two sheets overlap on 2010-12-01..2010-12-09; keep the second sheet for those days.
    first = first[first["InvoiceDate"] < "2010-12-01"]
    df = pd.concat([first, second], ignore_index=True)
    df = df.rename(columns={"Customer ID": "CustomerID"})
    df["Invoice"] = df["Invoice"].astype(str)
    df["StockCode"] = df["StockCode"].astype(str)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df[~df["StockCode"].isin(NON_PRODUCT) & ~df["StockCode"].str.startswith(("gift_", "DCGS"))]
    df = df[df["Price"] > 0].copy()
    df["is_return"] = df["Invoice"].str.startswith("C") | (df["Quantity"] < 0)
    df["revenue"] = df["Quantity"] * df["Price"]  # negative for returns
    df["date"] = df["InvoiceDate"].dt.normalize()
    df["region"] = df["Country"].where(df["Country"] == "United Kingdom", "International")
    return df


def aggregate(df: pd.DataFrame, freq_col: str) -> pd.DataFrame:
    sales = df[~df["is_return"]]
    g = sales.groupby(freq_col)
    out = pd.DataFrame({
        "gross_revenue": g["revenue"].sum(),
        "returns": df[df["is_return"]].groupby(freq_col)["revenue"].sum(),
        "orders": g["Invoice"].nunique(),
        "customers": g["CustomerID"].nunique(),
        "units": g["Quantity"].sum(),
        "uk_revenue": sales[sales["region"] == "United Kingdom"].groupby(freq_col)["revenue"].sum(),
        "intl_revenue": sales[sales["region"] == "International"].groupby(freq_col)["revenue"].sum(),
    }).fillna(0)
    out["net_revenue"] = out["gross_revenue"] + out["returns"]
    cols = ["net_revenue", "gross_revenue", "returns", "orders", "customers", "units", "uk_revenue", "intl_revenue"]
    return out[cols].round(2).reset_index()


def main(xlsx: str) -> None:
    df = clean(load(xlsx))
    full = df
    df = df[df["InvoiceDate"] <= CUTOFF].copy()
    df["week_start"] = df["date"] - pd.to_timedelta(df["date"].dt.weekday, unit="D")
    df["month"] = df["date"].dt.to_period("M").astype(str)

    aggregate(df, "week_start").to_csv(OUT / "weekly_sales.csv", index=False)
    aggregate(df, "date").to_csv(OUT / "daily_sales.csv", index=False)

    sales = df[~df["is_return"]]
    mc = (sales.groupby(["month", "Country"])
          .agg(revenue=("revenue", "sum"), orders=("Invoice", "nunique"), customers=("CustomerID", "nunique"))
          .round(2).reset_index())
    mc.to_csv(OUT / "monthly_country_sales.csv", index=False)

    tx = df[["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price", "CustomerID", "Country"]]
    tx.to_csv(OUT / "transactions_train.csv.gz", index=False, compression="gzip")

    # Answer key for the instructor only (folder is git-ignored).
    if "--with-key" in sys.argv:
        key = full[(full["InvoiceDate"] > CUTOFF) & (full["InvoiceDate"] < "2011-11-28")].copy()
        key["week_start"] = key["date"] - pd.to_timedelta(key["date"].dt.weekday, unit="D")
        k = aggregate(key, "week_start")[["week_start", "net_revenue"]]
        k.columns = ["week_start", "actual"]
        dest = OUT.parent / "instructor" / "answer_key.csv"
        k.to_csv(dest, index=False)
        print("answer key ->", dest)
    print("training data written to", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
