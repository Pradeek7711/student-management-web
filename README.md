
# Student Management System

A web-based Student Management System developed using Python and Django. The application allows users to manage student records through a simple and responsive interface.

## Features

- User registration and login
- Secure authentication and protected pages
- Add, view, edit and delete student records (CRUD)
- Search students by name
- Filter students by course
- Sort students by name and marks
- Pagination
- Dashboard with student statistics
- Export student records to CSV
- Form validation and success messages
- Responsive design for mobile devices

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Git and GitHub

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Pradeek7711/student-management-web.git
   ```

2. Navigate into the project folder:

   ```bash
   cd student-management-web
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

   **Windows:**
   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

7. Create an administrator account:

   ```bash
   python manage.py createsuperuser
   ```

8. Start the development server:

   ```bash
   python manage.py runserver
   ```

9. Open your browser:

   http://127.0.0.1:8000/

## Author

Developed as a practical Django web development project.
