PRAGMA foreign_keys = ON;

-- Suppliers
INSERT INTO suppliers (supplier_id, name, email, phone, address_line, city, state, postal_code)
VALUES
	(1, 'Acme Supplies', 'contact@acme.com', '555-1000', '123 Supply St', 'Metropolis', 'NY', '10001'),
	(2, 'Global Tech', 'sales@globaltech.com', '555-2000', '456 Silicon Ave', 'San Jose', 'CA', '95112'),
	(3, 'Fresh Farms', 'hello@freshfarms.co', '555-3000', '789 Green Way', 'Madison', 'WI', '53703'),
	(4, 'Paper & Co', 'orders@paperco.com', '555-4000', '101 Paper Rd', 'Portland', 'OR', '97201'),
	(5, 'Gizmo Works', 'info@gizmoworks.io', '555-5000', '202 Gadget Blvd', 'Austin', 'TX', '73301');

-- Products
INSERT INTO products (product_id, supplier_id, name, sku, category, unit_price, stock_quantity, is_active)
VALUES
	(1, 1, 'Stapler', 'STPL-100', 'Office', 9.99, 200, 1),
	(2, 4, 'Printer Paper (500 sheets)', 'PAPR-500', 'Office', 5.49, 1000, 1),
	(3, 2, 'Wireless Mouse', 'MSE-200', 'Electronics', 24.99, 150, 1),
	(4, 2, 'Mechanical Keyboard', 'KB-300', 'Electronics', 79.99, 120, 1),
	(5, 5, 'USB-C Cable', 'USBC-001', 'Electronics', 7.99, 500, 1);

-- Customers
INSERT INTO customers (customer_id, first_name, last_name, email, phone, address_line, city, state, postal_code, status)
VALUES
	(1, 'John', 'Doe', 'john.doe@example.com', '555-1111', '10 Main St', 'Springfield', 'IL', '62701', 'active'),
	(2, 'Jane', 'Smith', 'jane.smith@gmail.com', '555-2222', '22 Lakeview Dr', 'Madison', 'WI', '53703', 'active'),
	(3, 'Michael', 'Johnson', 'michael.j@gmail.com', '555-3333', '33 Oak Ave', 'Austin', 'TX', '73301', 'inactive'),
	(4, 'Emily', 'Davis', 'emily.davis@yahoo.com', '555-4444', '44 Pine Rd', 'Boulder', 'CO', '80301', 'active'),
	(5, 'James', 'Brown', 'james.brown@gmail.com', '555-5555', '55 Cedar Ln', 'Portland', 'OR', '97201', 'active');

-- Orders
INSERT INTO orders (order_id, customer_id, order_date, status, notes)
VALUES
	(1, 1, '2025-01-05', 'paid', 'First order'),
	(2, 2, '2025-01-06', 'shipped', 'Ships priority'),
	(3, 1, '2025-01-07', 'pending', NULL),
	(4, 4, '2025-01-08', 'cancelled', 'Customer cancelled'),
	(5, 5, '2025-01-09', 'paid', NULL);

-- Order items
INSERT INTO order_items (order_item_id, order_id, product_id, quantity, unit_price)
VALUES
	(1, 1, 1, 2, 9.99),   -- 2 Staplers
	(2, 1, 3, 1, 24.99),  -- 1 Wireless Mouse
	(3, 2, 2, 3, 5.49),   -- 3 Packs of Paper
	(4, 3, 5, 4, 7.99),   -- 4 USB-C Cables
	(5, 5, 4, 1, 79.99);  -- 1 Keyboard