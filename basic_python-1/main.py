import mysql.connector
from mysql.connector import Error

def test_db_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",          # change if different
            password="Pranav123!!!",  # change this
            database="fastapi_practise"   # change this
        )

        if connection.is_connected():
            print("✅ Connected to MySQL database successfully!")
            db_info = connection.get_server_info()
            print("MySQL Server version:", db_info)

    except Error as e:
        print("❌ Error while connecting to MySQL:", e)

    finally:
        if 'connection' in locals() and connection.is_connected():
            connection.close()
            print("🔒 MySQL connection closed.")

if __name__ == "__main__":
    test_db_connection()
