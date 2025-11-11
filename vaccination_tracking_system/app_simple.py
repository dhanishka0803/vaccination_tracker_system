from flask import Flask, render_template, request, redirect, url_for, flash, make_response
import json
from datetime import datetime, timedelta
from models import User, Vaccine, Vaccination, Database
from config import Config
import io
import csv

app = Flask(__name__)
app.config.from_object(Config)

@app.route('/')
def index():
    users = request.form.get('users', [])
    return render_template('index.html', users=users)

@app.route('/search_users', methods=['POST'])
def search_users():
    search_term = request.form.get('search_term', '')
    if search_term:
        users = User.search_users(search_term)
        if not users:
            flash('No users found matching your search.', 'warning')
        return render_template('index.html', users=users)
    else:
        flash('Please enter a search term.', 'error')
        return redirect(url_for('index'))

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        
        if name and age and gender:
            try:
                user_id = User.create_user(name, int(age), gender)
                flash(f'User {name} added successfully!', 'success')
                return redirect(url_for('add_user'))
            except Exception as e:
                flash(f'Error adding user: {str(e)}', 'error')
        else:
            flash('Please fill in all fields.', 'error')
    
    users = User.get_all_users()
    vaccines = Vaccine.get_all_vaccines()
    return render_template('add_user.html', users=users, vaccines=vaccines)

@app.route('/add_vaccine', methods=['GET', 'POST'])
def add_vaccine():
    if request.method == 'POST':
        vaccine_name = request.form.get('vaccine_name')
        manufacturer = request.form.get('manufacturer')
        
        if vaccine_name and manufacturer:
            try:
                vaccine_id = Vaccine.create_vaccine(vaccine_name, manufacturer)
                flash(f'Vaccine {vaccine_name} added successfully!', 'success')
                return redirect(url_for('add_vaccine'))
            except Exception as e:
                flash(f'Error adding vaccine: {str(e)}', 'error')
        else:
            flash('Please fill in all fields.', 'error')
    
    # Get vaccines with dose counts
    db = Database()
    query = """
    SELECT v.*, COUNT(vac.id) as total_doses
    FROM vaccines v
    LEFT JOIN vaccinations vac ON v.id = vac.vaccine_id
    GROUP BY v.id
    ORDER BY v.vaccine_name
    """
    db.cursor.execute(query)
    vaccines = db.cursor.fetchall()
    db.close()
    
    recent_vaccinations = Vaccination.get_all_vaccinations()[:10]
    today = datetime.now().date()
    
    return render_template('add_vaccine.html', vaccines=vaccines, recent_vaccinations=recent_vaccinations, today=today)

@app.route('/add_vaccination', methods=['POST'])
def add_vaccination():
    user_id = request.form.get('user_id')
    vaccine_id = request.form.get('vaccine_id')
    dose_number = request.form.get('dose_number')
    dose_date = request.form.get('dose_date')
    
    if user_id and vaccine_id and dose_number and dose_date:
        try:
            vaccination_id = Vaccination.create_vaccination(
                int(user_id), int(vaccine_id), int(dose_number), dose_date
            )
            flash('Vaccination record added successfully!', 'success')
        except Exception as e:
            flash(f'Error adding vaccination: {str(e)}', 'error')
    else:
        flash('Please fill in all fields.', 'error')
    
    return redirect(url_for('add_user'))

@app.route('/dashboard')
def dashboard():
    db = Database()
    
    # Get statistics
    db.cursor.execute("SELECT COUNT(*) as count FROM users")
    total_users = db.cursor.fetchone()['count']
    
    db.cursor.execute("SELECT COUNT(*) as count FROM vaccinations")
    total_vaccinations = db.cursor.fetchone()['count']
    
    upcoming_doses = Vaccination.get_upcoming_doses(7)
    missed_doses = Vaccination.get_missed_doses()
    
    stats = {
        'total_users': total_users,
        'total_vaccinations': total_vaccinations,
        'upcoming_doses': len(upcoming_doses),
        'missed_doses': len(missed_doses)
    }
    
    # Chart data for vaccination distribution
    query = """
    SELECT v.vaccine_name, COUNT(vac.id) as count
    FROM vaccines v
    LEFT JOIN vaccinations vac ON v.id = vac.vaccine_id
    GROUP BY v.id, v.vaccine_name
    HAVING count > 0
    ORDER BY count DESC
    """
    db.cursor.execute(query)
    vaccine_data = db.cursor.fetchall()
    
    # Monthly trend data
    query = """
    SELECT DATE_FORMAT(dose_date, '%Y-%m') as month, COUNT(*) as count
    FROM vaccinations
    WHERE dose_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
    GROUP BY month
    ORDER BY month
    """
    db.cursor.execute(query)
    monthly_data = db.cursor.fetchall()
    
    db.close()
    
    chart_data = {
        'vaccine_names': json.dumps([item['vaccine_name'] for item in vaccine_data]),
        'vaccine_counts': json.dumps([item['count'] for item in vaccine_data]),
        'months': json.dumps([item['month'] for item in monthly_data]),
        'monthly_counts': json.dumps([item['count'] for item in monthly_data])
    }
    
    return render_template('dashboard.html', 
                         stats=stats, 
                         upcoming_doses=upcoming_doses, 
                         missed_doses=missed_doses,
                         chart_data=chart_data)

@app.route('/report')
def report():
    db = Database()
    
    # Report statistics
    db.cursor.execute("SELECT COUNT(*) as count FROM vaccinations")
    total_records = db.cursor.fetchone()['count']
    
    db.cursor.execute("SELECT COUNT(DISTINCT user_id) as count FROM vaccinations")
    unique_users = db.cursor.fetchone()['count']
    
    db.cursor.execute("SELECT COUNT(*) as count FROM vaccines")
    vaccine_types = db.cursor.fetchone()['count']
    
    db.cursor.execute("SELECT COUNT(*) as count FROM vaccinations WHERE MONTH(dose_date) = MONTH(CURDATE()) AND YEAR(dose_date) = YEAR(CURDATE())")
    this_month = db.cursor.fetchone()['count']
    
    report_stats = {
        'total_records': total_records,
        'unique_users': unique_users,
        'vaccine_types': vaccine_types,
        'this_month': this_month
    }
    
    # Vaccine summary
    query = """
    SELECT v.vaccine_name, v.manufacturer,
           COUNT(vac.id) as total_doses,
           COUNT(DISTINCT vac.user_id) as unique_users,
           AVG(vac.dose_number) as avg_doses,
           MAX(vac.dose_date) as last_administered
    FROM vaccines v
    LEFT JOIN vaccinations vac ON v.id = vac.vaccine_id
    GROUP BY v.id, v.vaccine_name, v.manufacturer
    ORDER BY total_doses DESC
    """
    db.cursor.execute(query)
    vaccine_summary = db.cursor.fetchall()
    
    # User summary
    query = """
    SELECT u.name, u.age, u.gender,
           COUNT(v.id) as total_vaccinations,
           COUNT(DISTINCT v.vaccine_id) as different_vaccines,
           MAX(v.dose_date) as last_vaccination
    FROM users u
    LEFT JOIN vaccinations v ON u.id = v.user_id
    GROUP BY u.id, u.name, u.age, u.gender
    ORDER BY total_vaccinations DESC
    """
    db.cursor.execute(query)
    user_summary = db.cursor.fetchall()
    
    # Age group distribution
    query = """
    SELECT 
        CASE 
            WHEN age < 18 THEN 'Under 18'
            WHEN age BETWEEN 18 AND 30 THEN '18-30'
            WHEN age BETWEEN 31 AND 50 THEN '31-50'
            WHEN age BETWEEN 51 AND 65 THEN '51-65'
            ELSE 'Over 65'
        END as age_group,
        COUNT(*) as count
    FROM users
    GROUP BY age_group
    ORDER BY count DESC
    """
    db.cursor.execute(query)
    age_data = db.cursor.fetchall()
    
    # Gender distribution
    query = "SELECT gender, COUNT(*) as count FROM users GROUP BY gender"
    db.cursor.execute(query)
    gender_data = db.cursor.fetchall()
    
    db.close()
    
    age_groups = {
        'labels': json.dumps([item['age_group'] for item in age_data]),
        'counts': json.dumps([item['count'] for item in age_data])
    }
    
    gender_dist = {
        'labels': json.dumps([item['gender'] for item in gender_data]),
        'counts': json.dumps([item['count'] for item in gender_data])
    }
    
    today = datetime.now().date()
    
    return render_template('report.html',
                         report_stats=report_stats,
                         vaccine_summary=vaccine_summary,
                         user_summary=user_summary,
                         age_groups=age_groups,
                         gender_dist=gender_dist,
                         today=today)

@app.route('/download_report/<report_type>')
def download_report(report_type):
    db = Database()
    
    if report_type == 'all_vaccinations':
        query = """
        SELECT v.id, u.name as user_name, u.age, u.gender,
               vac.vaccine_name, vac.manufacturer,
               v.dose_number, v.dose_date, v.created_at
        FROM vaccinations v
        JOIN users u ON v.user_id = u.id
        JOIN vaccines vac ON v.vaccine_id = vac.id
        ORDER BY v.dose_date DESC
        """
        filename = 'all_vaccinations.csv'
        
    elif report_type == 'vaccine_summary':
        query = """
        SELECT v.vaccine_name, v.manufacturer,
               COUNT(vac.id) as total_doses,
               COUNT(DISTINCT vac.user_id) as unique_users,
               MAX(vac.dose_date) as last_administered
        FROM vaccines v
        LEFT JOIN vaccinations vac ON v.id = vac.vaccine_id
        GROUP BY v.id, v.vaccine_name, v.manufacturer
        ORDER BY total_doses DESC
        """
        filename = 'vaccine_summary.csv'
        
    elif report_type == 'user_summary':
        query = """
        SELECT u.name, u.age, u.gender,
               COUNT(v.id) as total_vaccinations,
               COUNT(DISTINCT v.vaccine_id) as different_vaccines,
               MAX(v.dose_date) as last_vaccination
        FROM users u
        LEFT JOIN vaccinations v ON u.id = v.user_id
        GROUP BY u.id, u.name, u.age, u.gender
        ORDER BY total_vaccinations DESC
        """
        filename = 'user_summary.csv'
        
    elif report_type == 'upcoming_doses':
        future_date = datetime.now() + timedelta(days=30)
        query = """
        SELECT v.dose_date, u.name as user_name, u.age,
               vac.vaccine_name, v.dose_number
        FROM vaccinations v
        JOIN users u ON v.user_id = u.id
        JOIN vaccines vac ON v.vaccine_id = vac.id
        WHERE v.dose_date BETWEEN CURDATE() AND %s
        ORDER BY v.dose_date
        """
        db.cursor.execute(query, (future_date.date(),))
        data = db.cursor.fetchall()
        filename = 'upcoming_doses.csv'
    else:
        flash('Invalid report type.', 'error')
        return redirect(url_for('report'))
    
    if report_type != 'upcoming_doses':
        db.cursor.execute(query)
        data = db.cursor.fetchall()
    
    db.close()
    
    # Create CSV
    output = io.StringIO()
    if data:
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    
    # Create response
    response = make_response(output.getvalue())
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = f'attachment; filename={filename}'
    
    return response

if __name__ == '__main__':
    print("Starting Vaccination Tracker System...")
    print("Make sure MySQL is running and database is created!")
    print("Access the application at: http://127.0.0.1:5000/")
    app.run(debug=True, host='127.0.0.1', port=5000)