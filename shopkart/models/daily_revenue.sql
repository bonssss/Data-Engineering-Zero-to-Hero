select order_date, count(*) as orders, round(sum(amount)) as revenue
from {{ source('raw', 'fact_orders') }}
where status = 'DELIVERED'
group by order_date
