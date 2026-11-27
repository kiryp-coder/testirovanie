SELECT
    products.id,
    products.name,
    categories.name AS category,
    products.price
FROM products
JOIN categories ON categories.id = products.category_id
WHERE products.price > (
    SELECT AVG(same_category.price)
    FROM products AS same_category
    WHERE same_category.category_id = products.category_id
)
ORDER BY products.price;
