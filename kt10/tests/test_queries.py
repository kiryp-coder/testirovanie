from decimal import Decimal

from db import insert_is_rejected, reset_database, run_query


def get_column(rows, position):
    values = []
    for row in rows:
        values.append(row[position])
    return values


def test_query_1_clients_and_totals():
    reset_database()
    rows = run_query("q1_clients_current_month.sql")

    assert get_column(rows, 1) == ["Иванов Иван", "Петрова Анна", "Смирнова Ольга"]
    assert get_column(rows, 2) == [Decimal("70000.00"), Decimal("13000.00"), Decimal("2700.00")]


def test_query_1_order_from_previous_month_is_not_counted():
    reset_database()
    rows = run_query("q1_clients_current_month.sql")

    assert "Сидоров Пётр" not in get_column(rows, 1)


def test_query_2_products_sorted_by_price():
    reset_database()
    rows = run_query("q2_products_above_category_average.sql")

    assert get_column(rows, 1) == ["Учебник SQL", "Куртка", "Смартфон", "Ноутбук"]


def test_query_2_price_equal_to_average_is_not_included():
    reset_database()
    rows = run_query("q2_products_above_category_average.sql")

    assert "Кофе" not in get_column(rows, 1)
    assert "Чай" not in get_column(rows, 1)


def test_query_3_only_orders_with_electronics():
    reset_database()
    rows = run_query("q3_orders_with_electronics.sql")

    assert sorted(get_column(rows, 0)) == [1, 2, 4, 7]


def test_query_3_orders_sorted_by_date():
    reset_database()
    rows = run_query("q3_orders_with_electronics.sql")
    dates = get_column(rows, 1)

    assert dates == sorted(dates)


def test_query_4_clients_sorted_by_name():
    reset_database()
    rows = run_query("q4_clients_without_orders_last_year.sql")

    assert get_column(rows, 1) == ["Андреев Борис", "Кузнецов Алексей", "Петрова Анна", "Смирнова Ольга"]


def test_query_4_order_on_december_31_last_year_counts():
    reset_database()
    rows = run_query("q4_clients_without_orders_last_year.sql")

    assert "Сидоров Пётр" not in get_column(rows, 1)


def test_query_5_products_never_ordered():
    reset_database()
    rows = run_query("q5_products_never_ordered.sql")

    assert get_column(rows, 1) == ["Роман «Мастер и Маргарита»", "Чай", "Чехол для телефона"]


def test_negative_price_is_rejected():
    assert insert_is_rejected("INSERT INTO products (name, category_id, price) VALUES ('Брак', 1, -10)")


def test_zero_quantity_is_rejected():
    assert insert_is_rejected("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (1, 1, 0, 100)")


def test_order_of_unknown_client_is_rejected():
    assert insert_is_rejected("INSERT INTO orders (client_id, order_date) VALUES (999, CURRENT_DATE)")


def test_duplicate_email_is_rejected():
    assert insert_is_rejected("INSERT INTO clients (full_name, email) VALUES ('Дубль', 'ivanov@example.com')")
