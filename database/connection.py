import mysql.connector
from mysql.connector import Error
from config import MYSQL_CONFIG

class Database:
    def __enter__(self):
        try:
            self.connection = mysql.connector.connect(**MYSQL_CONFIG)
            self.cursor = self.connection.cursor(dictionary=True)
            return self.cursor
        except Error as e:
            print("Database connection error:", e)
            return None

    def __exit__(self, exc_type, exc_val, exc_tb):
        if hasattr(self, "connection") and self.connection.is_connected():
            self.connection.commit()
            self.cursor.close()
            self.connection.close()
