# row_vs_column.py: Row store vs column store: the same analytics query on 5 million orders in PostgreSQL and DuckDB.
# Needs the Postgres container from the Python module:  docker start pg
import time
import duckdb, psycopg

N = 5_000_000
DSN = "postgresql://postgres:shopkart@localhost:5434/postgres"
QUERY = "SELECT city, count(*), sum(amount) FROM big_orders GROUP BY city ORDER BY 3 DESC"
GEN = f"""SELECT i AS order_id, (ARRAY['Kolkata','Mumbai','Delhi','Bengaluru','Pune'])[1 + (i % 5)] AS city,
                 199 + i % 4801 AS amount, 'DELIVERED' AS status, 'note ' || i AS note
          FROM generate_series(1, {N}) AS t(i)"""

with psycopg.connect(DSN, autocommit=True) as pg:
    pg.execute("DROP TABLE IF EXISTS big_orders")
    pg.execute(f"CREATE TABLE big_orders AS {GEN}")
    pg.execute("ANALYZE big_orders")
    pg.execute(QUERY)  # warm up
    t = time.perf_counter(); pg.execute(QUERY).fetchall(); pg_s = time.perf_counter() - t

duck = duckdb.connect()
duck.sql(f"CREATE TABLE big_orders AS {GEN}")
duck.sql(QUERY).fetchall()
t = time.perf_counter(); duck.sql(QUERY).fetchall(); duck_s = time.perf_counter() - t

print(f"PostgreSQL (row store):  {pg_s:.2f}s")
print(f"DuckDB (column store):   {duck_s:.3f}s  ->  {pg_s / duck_s:.0f}x faster for this query")
