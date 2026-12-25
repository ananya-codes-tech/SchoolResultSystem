# School Result Management System

A RESTful School Result Management System built using Django REST Framework and MySQL.

## Features

- Student Management
- Academic Year Management
- Class and Section Management
- Subject Management
- Exam Management
- Student Enrollment
- Marks Management
- Grade Management
- Grace Marks
- Result History
- REST APIs
- Swagger API Documentation

## Technologies Used

- Python
- Django
- Django REST Framework
- MySQL
- drf-spectacular

## Run the Project

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API Documentation

- `/api/schema/swagger-ui/`

## Database

This project uses **MySQL**.

## Database Configuration

This project uses MySQL.

Create a MySQL database, for example:

```sql
CREATE DATABASE school_result_db;
```

Then update the `DATABASES` configuration in `config/settings.py` with your own MySQL username and password.

After configuring the database, run:

```bash
python manage.py migrate
python manage.py runserver
```