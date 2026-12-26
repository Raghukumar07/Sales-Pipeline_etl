CREATE TABLE IF NOT EXISTS dim_customer (
  customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT, UNIQUE (name, city));


CREATE TABLE IF NOT EXISTS dim_product (
  product_id INTEGER PRIMARY KEY, name TEXT UNIQUE, category TEXT);

  
CREATE TABLE IF NOT EXISTS fact_sales (
  order_id INTEGER PRIMARY KEY, order_date TEXT,
  customer_id INTEGER REFERENCES dim_customer(customer_id),
  product_id INTEGER REFERENCES dim_product(product_id),
  quantity INTEGER, price REAL, amount REAL);
