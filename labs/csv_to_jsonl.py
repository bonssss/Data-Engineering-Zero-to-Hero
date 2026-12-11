# csv_to_jsonl.py: Read one day of orders (CSV), keep delivered ones, write JSON Lines.
import csv, json
from pathlib import Path

src = Path("data/orders/orders_2026-11-01.csv")
out = Path("out/delivered_2026-11-01.jsonl")
out.parent.mkdir(exist_ok=True)

kept = 0
with src.open(newline="") as f, out.open("w") as w:
    for row in csv.DictReader(f):
        if row["status"] != "DELIVERED":
            continue
        row["quantity"] = int(row["quantity"])
        row["unit_price"] = float(row["unit_price"])
        row["amount"] = row["quantity"] * row["unit_price"]
        w.write(json.dumps(row) + "\n")
        kept += 1
print(f"wrote {kept} delivered orders to {out}")
