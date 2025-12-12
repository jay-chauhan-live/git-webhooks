import mysql.connector
import os
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()
# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'git_webhooks'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'zeenalbca'),
    'port': int(os.getenv('DB_PORT', 3306))
}

def get_db_connection():
    """Get MySQL database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def execute_query(query, params=None, fetch=False):
    """Execute MySQL query"""
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        cursor = connection.cursor()
        cursor.execute(query, params or ())
        
        if fetch:
            result = cursor.fetchall()
        else:
            connection.commit()
            # For INSERT queries, return the last inserted ID if available
            if query.strip().upper().startswith('INSERT'):
                result = cursor.lastrowid if cursor.lastrowid else cursor.rowcount
            else:
                result = cursor.rowcount
            
        cursor.close()
        connection.close()
        return result
    except Error as e:
        print(f"Database error: {e}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        if connection:
            connection.close()
        return None
