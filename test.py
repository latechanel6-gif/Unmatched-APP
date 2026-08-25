import pymysql

try:
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="xJ2-lf:MDnth9L5x__ke4",
        database="unmatched",
    )
    print("Успішне підключення до MySQL!")
    connection.close()
except Exception as e:
    print(f"Помилка: {e}")
