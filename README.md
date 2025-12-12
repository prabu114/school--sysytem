📘 Student Management System – Python & MySQL (XAMPP)

A simple and efficient Student Management System built using Python and MySQL.
This project performs all basic CRUD (Create, Read, Update, Delete) operations such as:

➕ Add New Student

✏️ Update Student Information

❌ Delete Student

📋 View All Students

🔍 Search Students by Name or ID

The program connects Python to a MySQL database (running on XAMPP) using the mysql-connector-python library.

🚀 Features

Add student name, age, class, and marks

Update student details through ID

Delete student records

View all student data from the database

Search by student name (partial match) or ID

Simple text-based menu

Clean and easy-to-understand Python code

🛠️ Technologies Used
Technology	Purpose
Python	Application logic
MySQL (XAMPP)	Database
mysql-connector-python	Connect Python with MySQL
🗄️ Database Setup

Run these SQL commands in phpMyAdmin:

CREATE DATABASE school;

USE school;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    class VARCHAR(20),
    marks FLOAT
);

📦 Installation
1️⃣ Install required Python package:
pip install mysql-connector-python

2️⃣ Start MySQL in XAMPP

Open phpMyAdmin and ensure the database is created.

3️⃣ Update your MySQL connection in Python (if needed):
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",   # add password if you set one
    database="school"
)

▶️ How to Run the Program
python student_manager.py

🧾 Folder Structure
/Student-Management-System
│
├── student_manager.py    # Main Python script
├── README.md             # Project documentation
└── (Optional) requirements.txt

📤 How to Push This Project to GitHub

Use these commands:

git init
git add .
git commit -m "Initial commit - Student Management System"
git branch -M main
git remote add origin https://github.com/yourusername/your-repo-name.git
git push -u origin main

🤝 Contributions

Contributions, issues, and feature requests are welcome!
Feel free to fork this repository and submit a pull request.

📄 License

This project is open-source and available under the MIT License.
