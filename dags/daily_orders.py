# dags/daily_orders.py: load one day of ShopKart orders per run, with retries. Backfill-friendly.
import csv, os
from datetime import datetime, timedelta
from pathlib import Path
from airflow.sdk import dag, task, get_current_context

DATA = Path(os.environ.get("SHOPKART_DATA", "/opt/airflow/data")) / "orders"  # the starter repo's data folder, mounted into the container


@dag(
    schedule="@daily",
    start_date=datetime(2026, 11, 24),
    end_date=datetime(2026, 11, 30),
    catchup=False,  # turn on, or use `airflow backfill create`, to run past days
    default_args={"retries": 3, "retry_delay": timedelta(minutes=1)},
    tags=["shopkart"],
)
def daily_orders():
    @task
    def extract() -> list[dict]:
        day = get_current_context()["logical_date"].strftime("%Y-%m-%d")
        path = DATA / f"orders_{day}.csv"
        if not path.exists():
            raise FileNotFoundError(path)  # Airflow retries, then marks the run failed
        with path.open(newline="") as f:
            return list(csv.DictReader(f))

    @task
    def summarise(rows: list[dict]) -> dict:
        good = [r for r in rows if r["quantity"].isdigit()]
        delivered = [r for r in good if r["status"] == "DELIVERED"]
        return {"orders": len(good), "bad_rows": len(rows) - len(good),
                "revenue": sum(int(r["quantity"]) * float(r["unit_price"]) for r in delivered)}

    @task
    def report(s: dict) -> None:
        print(f"{s['orders']} orders, {s['bad_rows']} bad rows, revenue ₹{s['revenue']:,.0f}")

    report(summarise(extract()))


daily_orders()
