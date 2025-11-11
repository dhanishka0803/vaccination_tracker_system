import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'vaccination-tracker-secret-key-2024'
    
    # MySQL Database Configuration
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'root'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or '#Dhanishka@821'
    MYSQL_DB = os.environ.get('MYSQL_DB') or 'vaccination_tracker'
    MYSQL_CURSORCLASS = 'DictCursor'