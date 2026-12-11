-- ShopKart: a small online shop's database (TeachTrails SQL course). Run this in PostgreSQL to follow along.
CREATE TABLE customers (
  customer_id  INT PRIMARY KEY,
  name         TEXT NOT NULL,
  city         TEXT,                 -- can be unknown (NULL)
  signup_date  DATE NOT NULL
);

CREATE TABLE products (
  product_id  INT PRIMARY KEY,
  name        TEXT NOT NULL,
  category    TEXT NOT NULL,
  price       NUMERIC(10, 2) NOT NULL CHECK (price > 0)
);

CREATE TABLE orders (
  order_id     INT PRIMARY KEY,
  customer_id  INT NOT NULL REFERENCES customers (customer_id),
  order_date   DATE NOT NULL,
  status       TEXT NOT NULL          -- PLACED, DELIVERED, CANCELLED, RETURNED
);

CREATE TABLE order_items (
  order_id    INT REFERENCES orders (order_id),
  product_id  INT REFERENCES products (product_id),
  quantity    INT NOT NULL CHECK (quantity > 0),
  unit_price  NUMERIC(10, 2) NOT NULL,
  PRIMARY KEY (order_id, product_id)
);

CREATE TABLE employees (
  emp_id      INT PRIMARY KEY,
  name        TEXT NOT NULL,
  manager_id  INT REFERENCES employees (emp_id),
  department  TEXT NOT NULL,
  salary      INT NOT NULL
);

CREATE TABLE logins (
  customer_id  INT REFERENCES customers (customer_id),
  login_date   DATE NOT NULL
);

INSERT INTO customers VALUES
  (1, 'Asha',   'Kolkata',   '2026-01-05'),
  (2, 'Rahul',  'Mumbai',    '2026-01-20'),
  (3, 'Priya',  'Bengaluru', '2026-02-03'),
  (4, 'Imran',  'Delhi',     '2026-02-14'),
  (5, 'Meera',  'Chennai',   '2026-03-01'),
  (6, 'Arjun',  'Kolkata',   '2026-03-18'),
  (7, 'Sara',   'Mumbai',    '2026-04-02'),
  (8, 'Vikram', NULL,        '2026-04-10');

INSERT INTO products VALUES
  (1, 'Headphones',        'Electronics', 1999),
  (2, 'Phone Case',        'Accessories',  299),
  (3, 'Smartwatch',        'Electronics', 4999),
  (4, 'Charger',           'Accessories',  499),
  (5, 'Laptop Stand',      'Accessories', 1299),
  (6, 'Bluetooth Speaker', 'Electronics', 2499);

INSERT INTO orders VALUES
  (101, 1, '2026-04-01', 'DELIVERED'), (102, 2, '2026-04-01', 'DELIVERED'),
  (103, 1, '2026-04-03', 'DELIVERED'), (104, 3, '2026-04-05', 'CANCELLED'),
  (105, 4, '2026-04-07', 'DELIVERED'), (106, 2, '2026-04-10', 'DELIVERED'),
  (107, 5, '2026-04-12', 'PLACED'),    (108, 6, '2026-04-15', 'DELIVERED'),
  (109, 1, '2026-05-02', 'DELIVERED'), (110, 3, '2026-05-04', 'DELIVERED'),
  (111, 4, '2026-05-09', 'DELIVERED'), (112, 2, '2026-05-11', 'RETURNED'),
  (113, 6, '2026-05-20', 'DELIVERED'), (114, 8, '2026-05-22', 'DELIVERED'),
  (115, 5, '2026-05-28', 'DELIVERED');

INSERT INTO order_items VALUES
  (101, 1, 1, 1999), (101, 2, 2, 299),
  (102, 3, 1, 4999),
  (103, 4, 3, 499),
  (104, 3, 1, 4999),
  (105, 1, 1, 1999), (105, 4, 1, 499),
  (106, 5, 1, 1299),
  (107, 2, 4, 299),
  (108, 3, 1, 4999), (108, 2, 1, 299),
  (109, 1, 2, 1999),
  (110, 5, 1, 1299), (110, 4, 2, 499),
  (111, 3, 1, 4999),
  (112, 1, 1, 1999),
  (113, 2, 3, 299),
  (114, 4, 1, 499),
  (115, 3, 1, 4999), (115, 5, 1, 1299);

INSERT INTO employees VALUES
  (1, 'Kavya',  NULL, 'Leadership', 300000),
  (2, 'Rohan',  1,    'Data',       180000),
  (3, 'Neha',   1,    'Sales',      160000),
  (4, 'Amit',   2,    'Data',       120000),
  (5, 'Divya',  2,    'Data',       120000),
  (6, 'Karan',  2,    'Data',        95000),
  (7, 'Pooja',  3,    'Sales',       90000),
  (8, 'Farhan', 3,    'Sales',       85000),
  (9, 'Ishaan', 3,    'Sales',      170000);

INSERT INTO logins VALUES
  (1, '2026-04-01'), (1, '2026-04-02'), (1, '2026-04-03'), (1, '2026-04-05'), (1, '2026-04-06'),
  (2, '2026-04-01'), (2, '2026-04-03'), (2, '2026-04-04'), (2, '2026-04-05'), (2, '2026-04-06'),
  (3, '2026-04-02');
