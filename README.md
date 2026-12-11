# ShopKart starter: Data Engineering Zero to Hero

Everything the labs at https://teachtrails.com/data-engineering/zero-to-hero/ need.

- `data/`: ShopKart's raw data. 200 customers, 12 products, 61 days of orders (one CSV per day, with one deliberately bad row on 2026-11-30) and 7 days of clickstream JSON. Re-create it any time with `python gen.py`.
- `shopkart-duckdb.sql`: the small ShopKart database used in the SQL module (open it with `duckdb shopkart.duckdb < shopkart-duckdb.sql`).
- `labs/`: the tested starter file for each lab.
- `dags/`: the Airflow DAGs from Module 8. The pipeline DAG runs `labs/etl.py`, the small dbt project in `shopkart/` and `labs/checks.py`.
- `docker-compose.yml`: PostgreSQL and Kafka for the labs that need them.

Setup: install uv (https://docs.astral.sh/uv/), then in this folder:

    uv venv && uv pip install duckdb pandas pyarrow requests pytest "psycopg[binary]" confluent-kafka
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    python labs/first_query.py
