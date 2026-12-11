# clean_orders.py: Clean and join ShopKart orders with customers and products, then write Parquet.
import pandas as pd
from pathlib import Path

orders = pd.concat(pd.read_csv(p) for p in sorted(Path("data/orders").glob("*.csv")))
orders["order_id"] = pd.to_numeric(orders["order_id"], errors="coerce")
orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
bad = orders["order_id"].isna() | orders["quantity"].isna()
print("dropped bad rows:", int(bad.sum()))
orders = orders[~bad].astype({"order_id": "int64", "quantity": "int64"})
orders["order_ts"] = pd.to_datetime(orders["order_ts"])
orders = orders.drop_duplicates("order_id")

customers = pd.read_csv("data/customers/customers.csv")
products = pd.read_csv("data/products.csv").rename(columns={"name": "product_name"})
df = orders.merge(customers[["customer_id", "city"]], on="customer_id", how="left").merge(products[["product_id", "product_name", "category"]], on="product_id", how="left")
df["amount"] = df["quantity"] * df["unit_price"]

Path("out").mkdir(exist_ok=True)
df.to_parquet("out/orders_clean.parquet", index=False)
print(df.shape)
print(df[df.status == "DELIVERED"].groupby("city")["amount"].sum().sort_values(ascending=False).head(3))
