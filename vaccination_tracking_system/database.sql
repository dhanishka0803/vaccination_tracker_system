-- Create database
CREATE DATABASE IF NOT EXISTS vaccination_tracker;
USE vaccination_tracker;

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create vaccines table
CREATE TABLE IF NOT EXISTS vaccines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vaccine_name VARCHAR(100) NOT NULL,
    manufacturer VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create vaccinations table
CREATE TABLE IF NOT EXISTS vaccinations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    vaccine_id INT NOT NULL,
    dose_number INT NOT NULL,
    dose_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (vaccine_id) REFERENCES vaccines(id) ON DELETE CASCADE
);

-- Insert sample data
INSERT INTO vaccines (vaccine_name, manufacturer) VALUES
('COVID-19 Pfizer', 'Pfizer-BioNTech'),
('COVID-19 Moderna', 'Moderna'),
('Hepatitis B', 'GSK'),
('Influenza', 'Sanofi'),
('MMR', 'Merck');

INSERT INTO users (name, age, gender) VALUES
('John Doe', 25, 'Male'),
('Jane Smith', 30, 'Female'),
('Mike Johnson', 22, 'Male'),
('Sarah Wilson', 28, 'Female');

INSERT INTO vaccinations (user_id, vaccine_id, dose_number, dose_date) VALUES
(1, 1, 1, '2024-01-15'),
(1, 1, 2, '2024-02-15'),
(2, 2, 1, '2024-01-20'),
(3, 3, 1, '2024-01-10'),
(4, 4, 1, '2024-12-20');