-- Operations and example queries for BrightMart (SQLite-first)
PRAGMA foreign_keys = ON;

-- Part 2.1: Deleting and Adding Columns
-- Add a new column to products
ALTER TABLE products ADD COLUMN weight_kg REAL NOT NULL DEFAULT 0 CHECK (weight_kg >= 0);

-- Delete a column (SQLite 3.35+ supports DROP COLUMN). Try this on modern SQLite:
-- NOTE: This will fail on older SQLite versions.
-- ALTER TABLE products DROP COLUMN is_active;

-- Fallback for older SQLite (table-rebuild pattern):
-- BEGIN TRANSACTION;
-- CREATE TABLE products_new (
--   product_id INTEGER PRIMARY KEY AUTOINCREMENT,
--   supplier_id INTEGER NOT NULL,
--   name TEXT NOT NULL,
--   sku TEXT NOT NULL UNIQUE,
--   category TEXT,
--   unit_price NUMERIC NOT NULL CHECK (unit_price >= 0),
--   stock_quantity INTEGER NOT NULL DEFAULT 0 CHECK (stock_quantity >= 0),
--   weight_kg REAL NOT NULL DEFAULT 0 CHECK (weight_kg >= 0),
--   created_at TEXT NOT NULL DEFAULT (datetime('now')),
--   FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id) ON UPDATE CASCADE
-- );
-- INSERT INTO products_new (product_id, supplier_id, name, sku, category, unit_price, stock_quantity, weight_kg, created_at)
--   SELECT product_id, supplier_id, name, sku, category, unit_price, stock_quantity, weight_kg, created_at FROM products;
-- DROP TABLE products;
-- ALTER TABLE products_new RENAME TO products;
-- COMMIT;

-- Part 2.2: Deleting and Updating Records
-- Update: set a customer inactive
UPDATE customers SET status = 'inactive' WHERE email = 'jane.smith@gmail.com';

-- Update: change product price
UPDATE products SET unit_price = unit_price * 1.05 WHERE category = 'Office';

-- Delete: remove a specific order item (safe, due to ON DELETE CASCADE on orders)
DELETE FROM order_items WHERE order_item_id = 4; -- removes 4 USB-C Cables from order 3

-- Delete: delete a cancelled order (will cascade order_items rows)
DELETE FROM orders WHERE order_id = 4 AND status = 'cancelled';


-- Part 3.1: Select Statements (at least three)
-- 1) Customers with Gmail addresses
SELECT customer_id, first_name, last_name, email FROM customers WHERE email LIKE '%@gmail.com';

-- 2) Products priced above $20
SELECT product_id, name, unit_price FROM products WHERE unit_price > 20 ORDER BY unit_price DESC;

-- 3) Orders with computed totals
SELECT
  o.order_id,
  c.first_name || ' ' || c.last_name AS customer_name,
  o.order_date,
  COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS order_total
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY o.order_id, customer_name, o.order_date
ORDER BY o.order_date;


-- Part 3.2: Ordering Data (ASC/DESC)
-- Products sorted by price ascending
SELECT product_id, name, unit_price FROM products ORDER BY unit_price ASC;

-- Products sorted by price descending, then name ascending for ties
SELECT product_id, name, unit_price FROM products ORDER BY unit_price DESC, name ASC;


-- Part 4.2: Aggregate Functions
-- Total revenue (sum of all line totals)
SELECT COALESCE(SUM(quantity * unit_price), 0) AS total_revenue FROM order_items;

-- Average product price by category
SELECT category, AVG(unit_price) AS avg_price FROM products GROUP BY category;

-- Min/Max price overall
SELECT MIN(unit_price) AS min_price, MAX(unit_price) AS max_price FROM products;

-- Distinct email domains among customers
SELECT DISTINCT SUBSTR(email, INSTR(email, '@') + 1) AS email_domain FROM customers ORDER BY email_domain;

-- Count of orders by status
SELECT status, COUNT(*) AS num_orders FROM orders GROUP BY status;


-- Part 5: Join Operations
-- Inner join: orders with customers
SELECT o.order_id, o.order_date, o.status, c.first_name, c.last_name
FROM orders o
INNER JOIN customers c ON c.customer_id = o.customer_id
ORDER BY o.order_id;

-- Left join: products and their suppliers (including products even if supplier missing)
SELECT p.product_id, p.name AS product_name, s.name AS supplier_name
FROM products p
LEFT JOIN suppliers s ON s.supplier_id = p.supplier_id
ORDER BY p.product_id;

-- Right join (not supported in SQLite). Standard SQL example for other RDBMS:
-- SELECT p.product_id, p.name AS product_name, s.name AS supplier_name
-- FROM products p
-- RIGHT JOIN suppliers s ON s.supplier_id = p.supplier_id
-- ORDER BY s.supplier_id;

-- Equivalent of RIGHT JOIN for SQLite using LEFT JOIN by swapping tables:
SELECT p.product_id, p.name AS product_name, s.name AS supplier_name
FROM suppliers s
LEFT JOIN products p ON p.supplier_id = s.supplier_id
ORDER BY s.supplier_id;


-- Part 6: LIKE and wildcards
-- Names starting with 'J'
SELECT customer_id, first_name, last_name FROM customers WHERE first_name LIKE 'J%';

-- Emails containing '@gmail.com'
SELECT customer_id, email FROM customers WHERE email LIKE '%@gmail.com';

-- Product SKUs ending with digits '00' (underscore for single-char, percent for any-length)
SELECT product_id, sku FROM products WHERE sku LIKE '%-__0';