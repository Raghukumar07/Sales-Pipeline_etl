"""Sales pipeline: CSV -> clean -> star schema in SQLite."""
import sqlite3
from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent


def extract():
    return pd.read_csv(BASE / "sales.csv")


def transform(df):
    df = df.drop_duplicates(subset="order_id")
    df = df.dropna(subset=["quantity", "price"]).copy()  # skip incomplete orders
    for column in ["customer", "city"]:
        df[column] = df[column].str.strip().str.title()  # "john " -> "John"
    df["quantity"] = df["quantity"].astype(int)
    df["amount"] = df["quantity"] * df["price"]
    return df


def load(db, df):
    """Running this again does not create duplicates."""
    for row in df.to_dict("records"):
        db.execute("INSERT OR IGNORE INTO dim_customer (name, city) VALUES (?, ?)",
                (row["customer"], row["city"]))
        db.execute("INSERT OR IGNORE INTO dim_product (name, category) VALUES (?, ?)",
                (row["product"], row["category"]))
        customer_id = db.execute(
            "SELECT customer_id FROM dim_customer WHERE name = ? AND city = ?",
            (row["customer"], row["city"])).fetchone()[0]
        product_id = db.execute(
            "SELECT product_id FROM dim_product WHERE name = ?",
            (row["product"],)).fetchone()[0]
        db.execute("INSERT OR REPLACE INTO fact_sales VALUES (?, ?, ?, ?, ?, ?, ?)",
                (row["order_id"], row["order_date"], customer_id, product_id,
                    row["quantity"], row["price"], row["amount"]))


def main():
    db = sqlite3.connect(BASE / "sales.db")
    db.executescript((BASE / "schema.sql").read_text())
    with db:
        load(db, transform(extract()))
    for query in (BASE / "queries.sql").read_text().split(";"):
        if query.strip():
            print("\n" + query.strip().splitlines()[0])
            for row in db.execute(query):
                print(row)
    db.close()


if __name__ == "__main__":
    main()
