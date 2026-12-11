# load_postgres.py: Bulk-load ShopKart orders into PostgreSQL with COPY, then upsert a correction. Safe to re-run.
# Start Postgres:  docker run -d --name pg -e POSTGRES_PASSWORD=shopkart -p 5434:5432 postgres:17
import csv
from pathlib import Path
import psycopg

DSN = "postgresql://postgres:shopkart@localhost:5434/postgres"
with psycopg.connect(DSN) as con:
    con.execute("""CREATE TABLE IF NOT EXISTS orders (
        order_id bigint PRIMARY KEY, customer_id int, product_id int,
        quantity int, unit_price numeric(10,2), status text, order_ts timestamp)""")
    con.execute("CREATE TEMP TABLE stage (LIKE orders INCLUDING DEFAULTS) ON COMMIT DROP")
    with con.cursor().copy("COPY stage FROM STDIN") as copy:  # COPY: the fastest way in
        for path in sorted(Path("data/orders").glob("*.csv")):
            with path.open(newline="") as f:
                for r in csv.DictReader(f):
                    if r["order_id"].isdigit() and r["quantity"].isdigit():
                        copy.write_row([r["order_id"], r["customer_id"], r["product_id"], r["quantity"], r["unit_price"], r["status"], r["order_ts"]])
    # Upsert: new orders are inserted, existing ones updated, so re-running never duplicates
    con.execute("""INSERT INTO orders SELECT * FROM stage
        ON CONFLICT (order_id) DO UPDATE SET status = EXCLUDED.status, quantity = EXCLUDED.quantity""")
    con.execute("UPDATE orders SET status = 'RETURNED' WHERE order_id = 100001")
    print(con.execute("SELECT count(*), count(*) FILTER (WHERE status = 'RETURNED') FROM orders").fetchone())
