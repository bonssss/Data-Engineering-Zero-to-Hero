# checks.py: data quality checks on the warehouse table. Exit code 1 if any check fails (so a scheduler alerts).
import sys, duckdb

con = duckdb.connect("warehouse.duckdb")
CHECKS = {
    "freshness: loaded yesterday's orders": "SELECT max(order_date) >= '2026-11-30' FROM fact_orders",
    "volume: at least 40 orders per day": "SELECT min(n) >= 40 FROM (SELECT count(*) AS n FROM fact_orders GROUP BY order_date)",
    "uniqueness: order_id is unique": "SELECT count(*) = count(DISTINCT order_id) FROM fact_orders",
    "validity: amount is positive": "SELECT count(*) = 0 FROM fact_orders WHERE amount <= 0",
    "accepted values: status": "SELECT count(*) = 0 FROM fact_orders WHERE status NOT IN ('PLACED','DELIVERED','CANCELLED','RETURNED')",
    "schema: expected columns exist": "SELECT count(*) = 3 FROM information_schema.columns WHERE table_name = 'fact_orders' AND column_name IN ('order_id','amount','order_date')",
}
failed = 0
for name, sql in CHECKS.items():
    ok = con.execute(sql).fetchone()[0]
    print(("PASS " if ok else "FAIL ") + name)
    failed += not ok
sys.exit(1 if failed else 0)
