SELECT
    clients.id,
    clients.full_name,
    SUM(order_items.quantity * order_items.price) AS total_amount
FROM clients
JOIN orders ON orders.client_id = clients.id
JOIN order_items ON order_items.order_id = orders.id
WHERE EXTRACT(YEAR FROM orders.order_date) = EXTRACT(YEAR FROM CURRENT_DATE)
  AND EXTRACT(MONTH FROM orders.order_date) = EXTRACT(MONTH FROM CURRENT_DATE)
GROUP BY clients.id, clients.full_name
ORDER BY total_amount DESC;
