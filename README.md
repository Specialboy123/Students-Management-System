# Student Management System

A web-based application for managing student records using Django.

## Features
- Add, edit, view, and delete student records
- Responsive UI with Bootstrap
- SQLite database for storage

## Setup Instructions
1. Clone the repository:
   ```
   git clone https://github.com/Specialboy123/Students-Management-System.git
   cd Students-Management-System
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```
   python -m venv Student_management
   .\Student_management\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run migrations:
   ```
   python manage.py migrate
   ```
5. Start the development server:
   ```
   python manage.py runserver
   ```
6. Access the app at `http://127.0.0.1:8000/`

## Project Structure
```
Students-Management-System/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── students/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── templates/
│   │   └── students/
│   │       ├── index.html
│   │       ├── add_student.html
│   │       ├── edit_student.html
│   │       └── delete_student.html
│   └── static/
│       └── css/
│           └── bootstrap.min.css
└── student_manager/
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## License
This project is licensed under the MIT License.
