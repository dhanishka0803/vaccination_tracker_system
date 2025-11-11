import mysql.connector
from config import Config

def test_mysql_connection():
    try:
        # Test connection
        connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"SUCCESS: Connected to MySQL Server version: {version[0]}")
            
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"SUCCESS: Found {len(tables)} tables in database")
            
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"SUCCESS: Users in database: {user_count}")
            
            return True
            
    except mysql.connector.Error as e:
        print(f"ERROR: MySQL Connection Error: {e}")
        print("\nSOLUTIONS:")
        print("1. Run: python mysql_setup.py")
        print("2. Update password in config.py")
        print("3. Make sure MySQL service is running")
        return False
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    test_mysql_connection()