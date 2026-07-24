import os
import mysql.connector

from dotenv import load_dotenv
from mysql.connector import Error


# Load variables from .env file
load_dotenv()


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        return connection

    except Error as e:
        print(f"Database connection error: {e}")
        return None

    
# Temporary test code used to verify the MySQL database connection.
# If the connection is successful, a confirmation message is displayed.

'''
connection = get_connection()

if connection.is_connected():
    print("MySQL database connected successfully.")

connection.close()
'''