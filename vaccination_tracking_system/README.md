# Vaccination Tracker System

A comprehensive web-based vaccination tracking system built with Flask, MySQL, and Pandas to manage and monitor vaccination records for users.

## 🎯 Features

- **User Management**: Register and manage users (students/staff)
- **Vaccine Management**: Add and track different vaccine types
- **Vaccination Records**: Record and track vaccination doses
- **Dashboard**: Visual analytics with charts and statistics
- **Reports**: Generate comprehensive reports with CSV export
- **Search Functionality**: Search users by name
- **Responsive Design**: Bootstrap 5 responsive UI
- **Data Analytics**: Pandas-powered data analysis and reporting

## 🛠️ Technologies Used

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Data Processing**: Pandas
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Charts**: Chart.js
- **Icons**: Font Awesome

## 📋 Prerequisites

Before running this application, make sure you have:

- Python 3.7 or higher
- MySQL Server 5.7 or higher
- pip (Python package installer)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd vaccination_tracking_system
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup MySQL Database

1. **Start MySQL Server**
   - Make sure your MySQL server is running
   - Default connection: `localhost:3306`

2. **Create Database and Tables**
   ```bash
   mysql -u root -p < database.sql
   ```
   
   Or manually execute the SQL commands:
   ```sql
   mysql -u root -p
   source database.sql
   ```

3. **Update Database Configuration**
   - Open `config.py`
   - Update MySQL credentials if needed:
   ```python
   MYSQL_HOST = 'localhost'
   MYSQL_USER = 'root'
   MYSQL_PASSWORD = 'your_password'  # Update this
   MYSQL_DB = 'vaccination_tracker'
   ```

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000/`

## 📊 Database Structure

### Tables

1. **users**
   - `id` (Primary Key)
   - `name` (VARCHAR)
   - `age` (INT)
   - `gender` (ENUM: Male, Female, Other)
   - `created_at` (TIMESTAMP)

2. **vaccines**
   - `id` (Primary Key)
   - `vaccine_name` (VARCHAR)
   - `manufacturer` (VARCHAR)
   - `created_at` (TIMESTAMP)

3. **vaccinations**
   - `id` (Primary Key)
   - `user_id` (Foreign Key → users.id)
   - `vaccine_id` (Foreign Key → vaccines.id)
   - `dose_number` (INT)
   - `dose_date` (DATE)
   - `created_at` (TIMESTAMP)

## 🎮 Usage Guide

### 1. Home Page
- Overview of the system
- Quick access to main features
- User search functionality

### 2. Add User
- Register new users with name, age, and gender
- View all registered users
- Add vaccination records directly from user list

### 3. Add Vaccine
- Add new vaccine types with manufacturer details
- View all available vaccines
- Track vaccination statistics

### 4. Dashboard
- Visual statistics and analytics
- Charts showing vaccination distribution
- Upcoming doses (next 7 days)
- Missed doses tracking
- Monthly vaccination trends

### 5. Reports
- Comprehensive vaccination reports
- Export data as CSV files
- User and vaccine summaries
- Age group and gender distribution charts

## 📈 Report Types

1. **All Vaccinations**: Complete vaccination records
2. **Vaccine Summary**: Statistics by vaccine type
3. **User Summary**: Vaccination status by user
4. **Upcoming Doses**: Scheduled vaccinations

## 🔧 Configuration

### Environment Variables (Optional)
```bash
export SECRET_KEY="your-secret-key"
export MYSQL_HOST="localhost"
export MYSQL_USER="root"
export MYSQL_PASSWORD="your-password"
export MYSQL_DB="vaccination_tracker"
```

### Development Mode
The application runs in debug mode by default. For production:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## 🐛 Troubleshooting

### Common Issues

1. **MySQL Connection Error**
   - Verify MySQL server is running
   - Check credentials in `config.py`
   - Ensure database exists

2. **Module Import Errors**
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Or kill process using port 5000

### Database Issues

1. **Reset Database**
   ```sql
   DROP DATABASE vaccination_tracker;
   CREATE DATABASE vaccination_tracker;
   USE vaccination_tracker;
   source database.sql;
   ```

2. **Check Tables**
   ```sql
   USE vaccination_tracker;
   SHOW TABLES;
   DESCRIBE users;
   ```

## 📝 Sample Data

The system includes sample data:
- 4 sample users
- 5 vaccine types (COVID-19, Hepatitis B, Influenza, MMR)
- Sample vaccination records

## 🔒 Security Features

- Input validation and sanitization
- SQL injection prevention using parameterized queries
- CSRF protection with Flask secret key
- Form validation

## 🚀 Future Enhancements

- User authentication and authorization
- Email notifications for upcoming doses
- Mobile app integration
- Advanced reporting with more visualizations
- Batch import/export functionality
- Multi-language support

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all prerequisites are met
3. Ensure database is properly configured
4. Check application logs for error details

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Flask, MySQL, and Pandas**