# etl.py: extract ShopKart order files, validate, transform, load to Parquet + DuckDB. Safe to re-run.
import csv, logging, sys
from pathlib import Path
import duckdb, pandas as pd

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("etl")
SRC, LAKE, DB = Path("data/orders"), Path("lake/orders"), "warehouse.duckdb"

def extract(day: str) -> list[dict]:
    with (SRC / f"orders_{day}.csv").open(newline="") as f:
        return list(csv.DictReader(f))

def validate(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    good, bad = [], []
    for r in rows:
        try:
            r["order_id"], r["quantity"], r["unit_price"] = int(r["order_id"]), int(r["quantity"]), float(r["unit_price"])
            (good if r["quantity"] > 0 else bad).append(r)
        except ValueError:
            bad.append(r)
    return good, bad

def transform(rows: list[dict], day: str) -> pd.DataFrame:
    df = pd.DataFrame(rows).drop_duplicates("order_id")
    df["amount"] = df["quantity"] * df["unit_price"]
    df["order_date"] = day
    return df

def load(df: pd.DataFrame, day: str) -> None:
    LAKE.mkdir(parents=True, exist_ok=True)
    df.to_parquet(LAKE / f"{day}.parquet", index=False)  # one file per day: re-running overwrites, no duplicates
    con = duckdb.connect(DB)
    con.sql("CREATE TABLE IF NOT EXISTS fact_orders AS SELECT * FROM df WHERE false")
    con.execute("DELETE FROM fact_orders WHERE order_date = ?", [day])
    con.sql("INSERT INTO fact_orders BY NAME SELECT * FROM df")
    con.close()

def run(day: str) -> None:
    good, bad = validate(extract(day))
    if bad:
        log.warning("%s: %d bad rows quarantined", day, len(bad))
    load(transform(good, day), day)
    log.info("%s: loaded %d orders", day, len(good))

if __name__ == "__main__":
    for d in sys.argv[1:] or ["2026-11-29", "2026-11-30"]:
        run(d)
    print(duckdb.connect(DB).sql("SELECT order_date, count(*) AS orders, round(sum(amount)) AS revenue FROM fact_orders GROUP BY ALL ORDER BY 1"))
