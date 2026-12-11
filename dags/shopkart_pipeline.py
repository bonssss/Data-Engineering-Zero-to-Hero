# dags/shopkart_pipeline.py: the whole pipeline. ingest -> dbt build -> quality checks, every day.
import os
from datetime import datetime, timedelta
from airflow.sdk import dag
from airflow.providers.standard.operators.bash import BashOperator

PROJECT = os.environ.get("SHOPKART_PROJECT", "/opt/airflow/project")  # the starter repo folder, mounted into the container


@dag(
    schedule="0 6 * * *",  # 06:00 every day
    start_date=datetime(2026, 12, 1),
    catchup=False,
    max_active_runs=1,  # the DuckDB file allows one writer at a time
    default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
    tags=["shopkart"],
)
def shopkart_pipeline():
    ingest = BashOperator(task_id="ingest", bash_command=f"cd {PROJECT} && python labs/etl.py {{{{ macros.ds_add(ds, -1) }}}}")
    dbt_build = BashOperator(task_id="dbt_build", bash_command=f"cd {PROJECT}/shopkart && dbt build --profiles-dir .")
    checks = BashOperator(task_id="quality_checks", bash_command=f"cd {PROJECT} && python labs/checks.py")
    ingest >> dbt_build >> checks


shopkart_pipeline()
