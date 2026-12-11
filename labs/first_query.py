# first_query.py: First query: load ShopKart's orders into DuckDB and ask a business question.
# Run from the starter folder: python first_query.py
import duckdb

con = duckdb.connect("shopkart.duckdb")  # a database in one file
con.sql("CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv('data/orders/*.csv', ignore_errors = true)")
con.sql("CREATE OR REPLACE TABLE products AS SELECT * FROM read_csv('data/products.csv')")
print(con.sql("SELECT count(*) AS orders FROM orders"))
print(con.sql("""
    SELECT p.category, round(sum(o.quantity * o.unit_price)) AS revenue
    FROM orders o JOIN products p USING (product_id)
    WHERE o.status = 'DELIVERED'
    GROUP BY p.category ORDER BY revenue DESC
"""))
