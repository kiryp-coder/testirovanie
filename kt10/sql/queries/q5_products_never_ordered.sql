SELECT
    id,
    name,
    price
FROM products
WHERE id NOT IN (
    SELECT product_id
    FROM order_items
)
ORDER BY name;
