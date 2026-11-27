INSERT INTO categories (id, name) VALUES
    (1, 'Электроника'),
    (2, 'Одежда'),
    (3, 'Книги'),
    (4, 'Продукты');

INSERT INTO products (id, name, category_id, price) VALUES
    (1, 'Смартфон', 1, 30000),
    (2, 'Ноутбук', 1, 70000),
    (3, 'Наушники', 1, 5000),
    (4, 'Зарядное устройство', 1, 1500),
    (5, 'Футболка', 2, 1200),
    (6, 'Джинсы', 2, 4000),
    (7, 'Куртка', 2, 9000),
    (8, 'Роман «Мастер и Маргарита»', 3, 600),
    (9, 'Учебник SQL', 3, 1800),
    (10, 'Кофе', 4, 900),
    (11, 'Чай', 4, 900),
    (12, 'Чехол для телефона', NULL, 800);

INSERT INTO clients (id, full_name, email) VALUES
    (1, 'Иванов Иван', 'ivanov@example.com'),
    (2, 'Петрова Анна', 'petrova@example.com'),
    (3, 'Сидоров Пётр', 'sidorov@example.com'),
    (4, 'Смирнова Ольга', 'smirnova@example.com'),
    (5, 'Кузнецов Алексей', 'kuznetsov@example.com'),
    (6, 'Андреев Борис', 'andreev@example.com');

INSERT INTO orders (id, client_id, order_date, status) VALUES
    (1, 1, date_trunc('month', CURRENT_DATE)::date, 'delivered'),
    (2, 2, CURRENT_DATE, 'new'),
    (3, 2, date_trunc('month', CURRENT_DATE)::date, 'paid'),
    (4, 3, (date_trunc('month', CURRENT_DATE) - INTERVAL '1 day')::date, 'delivered'),
    (5, 4, CURRENT_DATE, 'new'),
    (6, 1, make_date(EXTRACT(YEAR FROM CURRENT_DATE)::int - 1, 6, 15), 'delivered'),
    (7, 3, make_date(EXTRACT(YEAR FROM CURRENT_DATE)::int - 1, 12, 31), 'delivered'),
    (8, 6, make_date(EXTRACT(YEAR FROM CURRENT_DATE)::int - 2, 3, 10), 'delivered');

INSERT INTO order_items (order_id, product_id, quantity, price) VALUES
    (1, 2, 1, 70000),
    (2, 3, 2, 5000),
    (2, 5, 1, 1200),
    (3, 9, 1, 1800),
    (4, 1, 1, 30000),
    (5, 10, 3, 900),
    (6, 6, 1, 4000),
    (7, 4, 2, 1500),
    (8, 7, 1, 9000);

SELECT setval('categories_id_seq', (SELECT MAX(id) FROM categories));
SELECT setval('products_id_seq', (SELECT MAX(id) FROM products));
SELECT setval('clients_id_seq', (SELECT MAX(id) FROM clients));
SELECT setval('orders_id_seq', (SELECT MAX(id) FROM orders));
