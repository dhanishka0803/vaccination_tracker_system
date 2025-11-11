import mysql.connector
from config import Config
from datetime import datetime, timedelta

class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        self.cursor = self.connection.cursor(dictionary=True)
    
    def close(self):
        self.cursor.close()
        self.connection.close()

class User:
    @staticmethod
    def create_user(name, age, gender):
        db = Database()
        query = "INSERT INTO users (name, age, gender) VALUES (%s, %s, %s)"
        db.cursor.execute(query, (name, age, gender))
        db.connection.commit()
        user_id = db.cursor.lastrowid
        db.close()
        return user_id
    
    @staticmethod
    def get_all_users():
        db = Database()
        db.cursor.execute("SELECT * FROM users ORDER BY name")
        users = db.cursor.fetchall()
        db.close()
        return users
    
    @staticmethod
    def get_user_by_id(user_id):
        db = Database()
        db.cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = db.cursor.fetchone()
        db.close()
        return user
    
    @staticmethod
    def search_users(search_term):
        db = Database()
        query = "SELECT * FROM users WHERE name LIKE %s ORDER BY name"
        db.cursor.execute(query, (f"%{search_term}%",))
        users = db.cursor.fetchall()
        db.close()
        return users

class Vaccine:
    @staticmethod
    def create_vaccine(vaccine_name, manufacturer):
        db = Database()
        query = "INSERT INTO vaccines (vaccine_name, manufacturer) VALUES (%s, %s)"
        db.cursor.execute(query, (vaccine_name, manufacturer))
        db.connection.commit()
        vaccine_id = db.cursor.lastrowid
        db.close()
        return vaccine_id
    
    @staticmethod
    def get_all_vaccines():
        db = Database()
        db.cursor.execute("SELECT * FROM vaccines ORDER BY vaccine_name")
        vaccines = db.cursor.fetchall()
        db.close()
        return vaccines
    
    @staticmethod
    def get_vaccine_by_id(vaccine_id):
        db = Database()
        db.cursor.execute("SELECT * FROM vaccines WHERE id = %s", (vaccine_id,))
        vaccine = db.cursor.fetchone()
        db.close()
        return vaccine

class Vaccination:
    @staticmethod
    def create_vaccination(user_id, vaccine_id, dose_number, dose_date):
        db = Database()
        query = "INSERT INTO vaccinations (user_id, vaccine_id, dose_number, dose_date) VALUES (%s, %s, %s, %s)"
        db.cursor.execute(query, (user_id, vaccine_id, dose_number, dose_date))
        db.connection.commit()
        vaccination_id = db.cursor.lastrowid
        db.close()
        return vaccination_id
    
    @staticmethod
    def get_all_vaccinations():
        db = Database()
        query = """
        SELECT v.*, u.name as user_name, u.age, u.gender, 
               vac.vaccine_name, vac.manufacturer
        FROM vaccinations v
        JOIN users u ON v.user_id = u.id
        JOIN vaccines vac ON v.vaccine_id = vac.id
        ORDER BY v.dose_date DESC
        """
        db.cursor.execute(query)
        vaccinations = db.cursor.fetchall()
        db.close()
        return vaccinations
    
    @staticmethod
    def get_upcoming_doses(days=7):
        db = Database()
        future_date = datetime.now() + timedelta(days=days)
        query = """
        SELECT v.*, u.name as user_name, vac.vaccine_name
        FROM vaccinations v
        JOIN users u ON v.user_id = u.id
        JOIN vaccines vac ON v.vaccine_id = vac.id
        WHERE v.dose_date BETWEEN CURDATE() AND %s
        ORDER BY v.dose_date
        """
        db.cursor.execute(query, (future_date.date(),))
        upcoming = db.cursor.fetchall()
        db.close()
        return upcoming
    
    @staticmethod
    def get_missed_doses():
        db = Database()
        query = """
        SELECT v.*, u.name as user_name, vac.vaccine_name
        FROM vaccinations v
        JOIN users u ON v.user_id = u.id
        JOIN vaccines vac ON v.vaccine_id = vac.id
        WHERE v.dose_date < CURDATE()
        ORDER BY v.dose_date
        """
        db.cursor.execute(query)
        missed = db.cursor.fetchall()
        db.close()
        return missed