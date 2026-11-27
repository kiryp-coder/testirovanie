SELECT
    id,
    full_name,
    email
FROM clients
WHERE id NOT IN (
    SELECT client_id
    FROM orders
    WHERE EXTRACT(YEAR FROM order_date) = EXTRACT(YEAR FROM CURRENT_DATE) - 1
)
ORDER BY full_name;
