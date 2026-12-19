
-- CUSTOMERS
INSERT INTO customers (customer_name, email, city, region)
VALUES
('Aarav Sharma', 'aarav@example.com', 'Mumbai', 'West'),
('Priya Mehta', 'priya@example.com', 'Indore', 'Central'),
('Rahul Verma', 'rahul@example.com', 'Delhi', 'North'),
('Sneha Patel', 'sneha@example.com', 'Ahmedabad', 'West'),
('Karan Singh', 'karan@example.com', 'Bengaluru', 'South'),
('Ananya Rao', 'ananya@example.com', 'Hyderabad', 'South');


-- PRODUCTS
INSERT INTO products (product_name, category, unit_price, unit_cost)
VALUES
('iPhone 16', 'Electronics', 75000, 62000),
('Samsung Galaxy S25', 'Electronics', 68000, 55000),
('Wireless Headphones', 'Accessories', 3500, 1800),
('Smart Watch', 'Accessories', 8000, 4500),
('Office Chair', 'Furniture', 12000, 8000),
('Study Table', 'Furniture', 9000, 6000),
('Running Shoes', 'Fashion', 4500, 2200),
('Backpack', 'Fashion', 1800, 800);


-- ORDERS
INSERT INTO orders (customer_id, order_date, status)
VALUES
(1, CURRENT_TIMESTAMP - INTERVAL '2 days', 'completed'),
(2, CURRENT_TIMESTAMP - INTERVAL '5 days', 'completed'),
(3, CURRENT_TIMESTAMP - INTERVAL '10 days', 'completed'),
(4, CURRENT_TIMESTAMP - INTERVAL '15 days', 'completed'),
(5, CURRENT_TIMESTAMP - INTERVAL '20 days', 'completed'),
(6, CURRENT_TIMESTAMP - INTERVAL '25 days', 'completed'),
(1, CURRENT_TIMESTAMP - INTERVAL '35 days', 'completed'),
(2, CURRENT_TIMESTAMP - INTERVAL '40 days', 'cancelled'),
(3, CURRENT_TIMESTAMP - INTERVAL '3 days', 'pending'),
(4, CURRENT_TIMESTAMP - INTERVAL '7 days', 'completed');


-- ORDER ITEMS
INSERT INTO order_items
(order_id, product_id, quantity, unit_price, unit_cost, discount_amount)
VALUES
(1, 1, 1, 75000, 62000, 2000),
(1, 3, 2, 3500, 1800, 200),
(2, 2, 1, 68000, 55000, 1000),
(2, 4, 1, 8000, 4500, 0),
(3, 3, 3, 3500, 1800, 300),
(3, 8, 2, 1800, 800, 100),
(4, 5, 1, 12000, 8000, 500),
(4, 7, 2, 4500, 2200, 300),
(5, 1, 1, 75000, 62000, 0),
(5, 6, 1, 9000, 6000, 500),
(6, 4, 2, 8000, 4500, 500),
(6, 7, 1, 4500, 2200, 0),
(7, 2, 1, 68000, 55000, 2000),
(7, 8, 3, 1800, 800, 100),
(8, 3, 1, 3500, 1800, 0),
(9, 1, 1, 75000, 62000, 0),
(10, 5, 1, 12000, 8000, 0);


-- PAYMENTS
INSERT INTO payments
(order_id, payment_date, amount, payment_method, payment_status)
VALUES
(1, CURRENT_TIMESTAMP - INTERVAL '2 days', 80000, 'UPI', 'paid'),
(2, CURRENT_TIMESTAMP - INTERVAL '5 days', 75000, 'Card', 'paid'),
(3, CURRENT_TIMESTAMP - INTERVAL '10 days', 13000, 'UPI', 'paid'),
(4, CURRENT_TIMESTAMP - INTERVAL '15 days', 25000, 'Card', 'paid'),
(5, CURRENT_TIMESTAMP - INTERVAL '20 days', 83500, 'Net Banking', 'paid'),
(6, CURRENT_TIMESTAMP - INTERVAL '25 days', 20000, 'UPI', 'paid'),
(7, CURRENT_TIMESTAMP - INTERVAL '35 days', 71500, 'Card', 'paid'),
(8, CURRENT_TIMESTAMP - INTERVAL '40 days', 3500, 'UPI', 'refunded'),
(9, CURRENT_TIMESTAMP - INTERVAL '3 days', 75000, 'Card', 'pending'),
(10, CURRENT_TIMESTAMP - INTERVAL '7 days', 12000, 'UPI', 'paid');


-- INVENTORY
INSERT INTO inventory
(product_id, warehouse_location, available_quantity, reserved_quantity)
VALUES
(1, 'Mumbai Warehouse', 25, 3),
(2, 'Delhi Warehouse', 30, 4),
(3, 'Indore Warehouse', 100, 10),
(4, 'Mumbai Warehouse', 45, 5),
(5, 'Bengaluru Warehouse', 15, 2),
(6, 'Delhi Warehouse', 20, 3),
(7, 'Indore Warehouse', 60, 8),
(8, 'Hyderabad Warehouse', 80, 5);
