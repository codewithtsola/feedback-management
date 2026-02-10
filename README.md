# Feedback Management System

A clean Python Flask application for collecting and managing user feedback.

## Features

- Submit feedback with name, email, rating, and message
- Admin dashboard with statistics
- Rating distribution visualization
- Delete feedback entries
- Responsive design
- Input validation and flash messages

## Installation

1. Install Flask:
```bash
pip install flask
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Navigate to the project folder:
```bash
cd feedback_system
```

2. Run the app:
```bash
python app.py
```

3. Open your browser:
- **User page:** http://127.0.0.1:5000/
- **Admin dashboard:** http://127.0.0.1:5000/admin

## Project Structure

```
feedback_system/
├── app.py                  # Main Flask application
├── database.db             # SQLite database (auto-created)
├── requirements.txt        # Python dependencies
├── templates/
│   ├── index.html         # User feedback form
│   └── admin.html         # Admin dashboard
└── static/
    └── style.css          # Styling
```

## Database Schema

```sql
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    rating INTEGER NOT NULL,
    message TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML5, CSS3

## What This Demonstrates

- CRUD operations (Create, Read, Delete)
- Database management with SQLite
- Form handling and validation
- Template rendering with Jinja2
- Responsive web design
- Data visualization (rating distribution)
- User feedback and flash messages

## Possible Extensions

- Add admin authentication
- Export feedback to CSV
- Email notifications
- Sentiment analysis
- REST API endpoints
- Deploy to Heroku/PythonAnywhere
