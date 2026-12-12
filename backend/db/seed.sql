-- Customers
INSERT INTO users (email_id, address) VALUES
('emma.clarke@email.com', '12 Maple St, Austin, TX'),
('james.tran@email.com', '88 Birch Ave, Denver, CO'),
('sofia.reyes@email.com', '4 Cedar Ln, Miami, FL');

-- Orders: one item each. Dates are relative to the day the database is created.
-- 10 days old: return window open. 40 days old: return window closed (limit is 30 days).
INSERT INTO orders (user_id, order_date) VALUES
(1, NOW() - INTERVAL '10 days'),  -- order 1: Emma, Bluetooth speaker, window open
(1, NOW() - INTERVAL '10 days'),  -- order 2: Emma, Noise-cancelling headphones, window open
(2, NOW() - INTERVAL '10 days'),  -- order 3: James, Smartwatch, window open
(2, NOW() - INTERVAL '40 days'),  -- order 4: James, Wireless earbuds, window closed
(3, NOW() - INTERVAL '40 days'),  -- order 5: Sofia, Tablet, window closed
(3, NOW() - INTERVAL '40 days');  -- order 6: Sofia, Robot vacuum, window closed

-- Items: the price comes from products, so the two cannot drift apart.
INSERT INTO order_items (order_id, product_id, item_price)
SELECT v.order_id, p.product_id, p.price
FROM (VALUES
  (1, 'Bluetooth speaker'),
  (2, 'Noise-cancelling headphones'),
  (3, 'Smartwatch'),
  (4, 'Wireless earbuds'),
  (5, 'Tablet'),
  (6, 'Robot vacuum')
) AS v(order_id, product_name)
JOIN products p ON p.name = v.product_name
ORDER BY v.order_id;
