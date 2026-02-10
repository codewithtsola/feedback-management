from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

DATABASE = 'database.db'

def init_db():
    """Initialize the database with the feedback table"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            rating INTEGER NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    """Get a database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/', methods=['GET', 'POST'])
def index():
    """Main page - submit feedback"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        rating = request.form.get('rating')
        message = request.form.get('message', '').strip()
        
        # Validation
        if not name or not rating or not message:
            flash('Please fill in all required fields', 'error')
            return redirect(url_for('index'))
        
        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                flash('Rating must be between 1 and 5', 'error')
                return redirect(url_for('index'))
        except ValueError:
            flash('Invalid rating', 'error')
            return redirect(url_for('index'))
        
        # Save to database
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO feedback (name, email, rating, message) VALUES (?, ?, ?, ?)',
            (name, email, rating, message)
        )
        conn.commit()
        conn.close()
        
        flash('Thank you for your feedback!', 'success')
        return redirect(url_for('index'))
    
    return render_template('index.html')

@app.route('/admin')
def admin():
    """Admin dashboard - view all feedback"""
    conn = get_db_connection()
    feedbacks = conn.execute('SELECT * FROM feedback ORDER BY timestamp DESC').fetchall()
    conn.close()
    
    # Calculate stats
    if feedbacks:
        total = len(feedbacks)
        avg_rating = sum(fb['rating'] for fb in feedbacks) / total
        rating_counts = {i: 0 for i in range(1, 6)}
        for fb in feedbacks:
            rating_counts[fb['rating']] += 1
    else:
        total = 0
        avg_rating = 0
        rating_counts = {i: 0 for i in range(1, 6)}
    
    stats = {
        'total': total,
        'average': round(avg_rating, 1),
        'counts': rating_counts
    }
    
    return render_template('admin.html', feedbacks=feedbacks, stats=stats)

@app.route('/delete/<int:feedback_id>')
def delete(feedback_id):
    """Delete a feedback entry"""
    conn = get_db_connection()
    conn.execute('DELETE FROM feedback WHERE id = ?', (feedback_id,))
    conn.commit()
    conn.close()
    
    flash('Feedback deleted', 'success')
    return redirect(url_for('admin'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
