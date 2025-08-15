# BrightMart Database Project

This project implements a small business database for "BrightMart" using SQLite and a simple Python Tkinter GUI.

- Database: `brightmart.db` (SQLite)
- Schema and seed SQL scripts: `schema.sql`, `seed_data.sql`
- Operations and example queries: `operations.sql`
- Setup script: `setup_db.py`
- GUI: `gui.py`

## Part 1: Database Design

- Business name: BrightMart
- Create database (RDBMS-agnostic):
  - MySQL/PostgreSQL:
    ```sql
    CREATE DATABASE brightmart_db;
    ```
  - SQLite: The database file is created on first connection (`brightmart.db`).

### Tables
1. `customers`
   - Stores customer profiles and contact information.
2. `suppliers`
   - Stores supplier contact and address information.
3. `products`
   - Catalog of products, linked to `suppliers`.
4. `orders`
   - Customer orders with status and dates.
5. `order_items`
   - Line items for each order, linking `orders` to `products`.

See `schema.sql` for full DDL with primary/foreign keys and constraints.

### Constraints used
- `PRIMARY KEY` on all tables
- `FOREIGN KEY` on `products.supplier_id`, `orders.customer_id`, `order_items.order_id`, `order_items.product_id`
- `UNIQUE` on `customers.email` and `products.sku`
- `NOT NULL` on key descriptive columns
- `CHECK` constraints on statuses and numeric ranges (e.g., non-negative prices/quantities)
- `DEFAULT` values for timestamps and statuses

## Part 2: Database Operations
- Column add/drop examples and record update/delete examples are in `operations.sql`.

## Part 3: Data Selection and Ordering
- Multiple `SELECT` examples (filters, ordering) in `operations.sql`.

## Part 4: Constraints and Functions
- Aggregate function examples (`SUM`, `AVG`, `MIN`, `MAX`, `COUNT`, `DISTINCT`) in `operations.sql`.

## Part 5: Joins
- `INNER JOIN`, `LEFT JOIN`, and `RIGHT JOIN` (note: SQLite does not support `RIGHT JOIN`; an equivalent `LEFT JOIN` inversion is provided) in `operations.sql`.

## Part 6: Wildcards and LIKE
- Examples using `LIKE` with `%` and `_` in `operations.sql`.

## Part 7: GUI
- A simple Tkinter GUI (`gui.py`) provides basic CRUD for `customers` and `products`.
- The GUI interacts with the SQLite database using SQL executed via Python's `sqlite3` module.

## How to run

1. Ensure Python 3 is installed. Tkinter is required for the GUI (`python3-tk` on some Linux distros).
2. Initialize the database (creates `brightmart.db`, tables, and seeds data):
   ```bash
   python3 /workspace/brightmart_db/setup_db.py
   ```
3. Launch the GUI:
   ```bash
   python3 /workspace/brightmart_db/gui.py
   ```

Optional: you can inspect and run individual SQL statements from `schema.sql`, `seed_data.sql`, and `operations.sql` using the `sqlite3` CLI:
```bash
sqlite3 /workspace/brightmart_db/brightmart.db ".mode box" ".headers on" "SELECT name FROM sqlite_master WHERE type='table';"
```

## Notes
- `RIGHT JOIN` is not available in SQLite. For demonstration, a standard SQL `RIGHT JOIN` example is provided in `operations.sql` for engines that support it (e.g., MySQL/PostgreSQL). An equivalent inverted `LEFT JOIN` is included for SQLite.
- Time columns use SQLite datetime functions and are stored as ISO 8601 text.