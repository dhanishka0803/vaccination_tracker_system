# MySQL Connection Fix

## The Problem
`Access denied for user 'root'@'localhost' (using password: NO/YES)`

## Solutions

### Option 1: Reset MySQL Root Password
```bash
# Stop MySQL service
net stop mysql

# Start MySQL without password
mysqld --skip-grant-tables

# In new terminal:
mysql -u root
USE mysql;
UPDATE user SET authentication_string=PASSWORD('password123') WHERE User='root';
FLUSH PRIVILEGES;
EXIT;
```

### Option 2: Use MySQL Workbench
1. Open MySQL Workbench
2. Create new connection with password
3. Test connection

### Option 3: Create New User
```sql
CREATE USER 'flaskuser'@'localhost' IDENTIFIED BY 'flaskpass123';
GRANT ALL PRIVILEGES ON vaccination_tracker.* TO 'flaskuser'@'localhost';
FLUSH PRIVILEGES;
```

Then update config.py:
```python
MYSQL_USER = 'flaskuser'
MYSQL_PASSWORD = 'flaskpass123'
```

### Option 4: Use Environment Variables
```bash
set MYSQL_PASSWORD=your_password
python app_simple.py
```

## Quick Test
```bash
python test_connection.py
```