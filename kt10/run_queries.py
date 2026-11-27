from db import reset_database, run_query

QUERY_FILES = [
    "q1_clients_current_month.sql",
    "q2_products_above_category_average.sql",
    "q3_orders_with_electronics.sql",
    "q4_clients_without_orders_last_year.sql",
    "q5_products_never_ordered.sql",
]


def main():
    reset_database()

    for file_name in QUERY_FILES:
        print("===", file_name)
        rows = run_query(file_name)
        for row in rows:
            print("  ", row)
        print("  строк:", len(rows))
        print()


if __name__ == "__main__":
    main()
