# sql_on_files.py: SQL straight over files: a folder of CSVs and a Parquet file, no loading step.
import duckdb

print(duckdb.sql("""
    SELECT strftime(order_ts, '%Y-%m') AS month, count(*) AS orders, round(sum(quantity * unit_price)) AS revenue
    FROM read_csv('data/orders/*.csv', ignore_errors = true)
    WHERE status = 'DELIVERED'
    GROUP BY month ORDER BY month
"""))
# Run pandas-for-data-engineers.py first to create this file
print(duckdb.sql("SELECT category, count(*) AS orders FROM 'out/orders_clean.parquet' GROUP BY ALL ORDER BY orders DESC"))
