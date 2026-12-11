# dags/hello_shopkart.py: your first DAG. Three tasks that run in order.
from datetime import datetime
from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator


@dag(schedule=None, start_date=datetime(2026, 12, 1), catchup=False, tags=["shopkart"])
def hello_shopkart():
    say_hi = BashOperator(task_id="say_hi", bash_command="echo 'Hello from Airflow'")

    @task
    def count_orders() -> int:
        return 42  # pretend we counted today's orders

    @task
    def report(n: int) -> None:
        print(f"ShopKart received {n} orders today")

    say_hi >> report(count_orders())


hello_shopkart()
