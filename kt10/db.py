import psycopg

CONNECTION_STRING = "postgresql://shop:shop_password@localhost:5433/shop"


def read_file(file_name):
    with open(file_name, encoding="utf-8") as file:
        text = file.read()
    return text


def reset_database():
    connection = psycopg.connect(CONNECTION_STRING)
    connection.execute(read_file("sql/01_schema.sql"))
    connection.execute(read_file("sql/02_data.sql"))
    connection.commit()
    connection.close()


def run_query(file_name):
    connection = psycopg.connect(CONNECTION_STRING)
    sql = read_file("sql/queries/" + file_name)
    rows = connection.execute(sql).fetchall()
    connection.close()
    return rows


def insert_is_rejected(sql):
    connection = psycopg.connect(CONNECTION_STRING)
    rejected = False
    try:
        connection.execute(sql)
    except psycopg.errors.IntegrityError:
        rejected = True
    connection.close()
    return rejected
