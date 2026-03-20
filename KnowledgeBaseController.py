from peewee import *

def connect():
    try:
        mysql_db = MySQLDatabase(
            "HelpDeskStogov",
            user="root",
            password="",
            host="127.0.0.1",
            port=3306
        )

        return mysql_db
    except:
        print(f'Ошибка подключения')
        return None


if __name__ == "__main__":
    # Проверка
    print(connect().connect())
