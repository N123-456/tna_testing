import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os
from db_queries import queries

# Load .env file
load_dotenv()

# Read DB credentials
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def connect_to_mysql(query_id=3):
    """
    Connect to MySQL DB and return query results
    """
    connection = None
    cursor = None
    records = []  # ✅ initialize inside function

    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        if connection.is_connected():
            print("✅ Connection successful")
            cursor = connection.cursor(dictionary=True)
            cursor.execute(queries[query_id])
            records = cursor.fetchall()  # ✅ fetch results

    except Error as e: 
        print(f"❌ Database error: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            print("🔒 Connection closed")

    return records  # ✅ return must be inside function
