import mysql.connector
from mysql.connector import Error
import getpass

def setup_mysql():
    print("MySQL Database Setup for Vaccination Tracker")
    print("=" * 50)
    
    # Get MySQL credentials
    host = input("MySQL Host (default: localhost): ") or "localhost"
    user = input("MySQL Username (default: root): ") or "root"
    password = getpass.getpass("MySQL Password: ")
    
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS vaccination_tracker")
            print("✅ Database 'vaccination_tracker' created successfully!")
            
            # Use the database
            cursor.execute("USE vaccination_tracker")
            
            # Create tables
            tables = [
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    gender ENUM('Male', 'Female', 'Other') NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS vaccines (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    vaccine_name VARCHAR(100) NOT NULL,
                    manufacturer VARCHAR(100) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS vaccinations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    vaccine_id INT NOT NULL,
                    dose_number INT NOT NULL,
                    dose_date DATE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (vaccine_id) REFERENCES vaccines(id) ON DELETE CASCADE
                )
                """
            ]
            
            for table_sql in tables:
                cursor.execute(table_sql)
            
            print("✅ Tables created successfully!")
            
            # Insert sample data
            sample_data = [
                "INSERT IGNORE INTO vaccines (vaccine_name, manufacturer) VALUES ('COVID-19 Pfizer', 'Pfizer-BioNTech')",
                "INSERT IGNORE INTO vaccines (vaccine_name, manufacturer) VALUES ('COVID-19 Moderna', 'Moderna')",
                "INSERT IGNORE INTO vaccines (vaccine_name, manufacturer) VALUES ('Hepatitis B', 'GSK')",
                "INSERT IGNORE INTO vaccines (vaccine_name, manufacturer) VALUES ('Influenza', 'Sanofi')",
                "INSERT IGNORE INTO vaccines (vaccine_name, manufacturer) VALUES ('MMR', 'Merck')",
                "INSERT IGNORE INTO users (name, age, gender) VALUES ('John Doe', 25, 'Male')",
                "INSERT IGNORE INTO users (name, age, gender) VALUES ('Jane Smith', 30, 'Female')",
                "INSERT IGNORE INTO users (name, age, gender) VALUES ('Mike Johnson', 22, 'Male')",
                "INSERT IGNORE INTO users (name, age, gender) VALUES ('Sarah Wilson', 28, 'Female')"
            ]
            
            for data_sql in sample_data:
                cursor.execute(data_sql)
            
            connection.commit()
            print("✅ Sample data inserted successfully!")
            
            print(f"\\n🎉 Setup Complete!")
            print(f"Update your config.py with:")
            print(f"MYSQL_PASSWORD = '{password}'")
            
    except Error as e:
        print(f"❌ Error: {e}")
        
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    setup_mysql()