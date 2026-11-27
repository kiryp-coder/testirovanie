SELECT DISTINCT
    orders.id,
    orders.order_date,
    clients.full_name AS client,
    orders.status
FROM orders
JOIN clients ON clients.id = orders.client_id
JOIN order_items ON order_items.order_id = orders.id
JOIN products ON products.id = order_items.product_id
JOIN categories ON categories.id = products.category_id
WHERE categories.name = 'Электроника'
ORDER BY orders.order_date, orders.id;
