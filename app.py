"""
Secure Login Application with Flask and SQLite
===============================================
A complete login authentication system featuring:
- User registration and login
- Password hashing with Werkzeug
- Session management
- SQL injection protection via parameterized queries
- Flash messages for user feedback
- Protected dashboard route
"""

import sqlite3
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session
)
from werkzeug.security import generate_password_hash, check_password_hash

# ---------------------------------------------------------------------------
# Initialize Flask Application
# ---------------------------------------------------------------------------
app = Flask(__name__)

# Secret key for session signing (change this to a random secret in production)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production-12345'


# ---------------------------------------------------------------------------
# Database Helper Functions
# ---------------------------------------------------------------------------
def get_db_connection():
    """
    Create and return a connection to the SQLite database.
    Enables foreign key support and row factory for dict-like access.
    """
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row          # Access columns by name
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn


def init_db():
    """
    Initialise the database and create the users table if it doesn't exist.
    Also seeds a default test user (admin@example.com / password123).
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Create users table with hashed password storage
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            email       TEXT    UNIQUE NOT NULL,
            password    TEXT    NOT NULL
        )
    ''')

    # Seed a default user for testing (email: admin@example.com, password: password123)
    default_email = 'admin@example.com'
    cursor.execute('SELECT id FROM users WHERE email = ?', (default_email,))
    if cursor.fetchone() is None:
        hashed_pw = generate_password_hash('password123')
        cursor.execute(
            'INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
            ('Admin User', default_email, hashed_pw)
        )

    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route('/')
def home():
    """Redirect root URL to the login page."""
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Login route — handles both displaying the form (GET) and
    authenticating the user (POST).
    """
    # If user is already logged in, redirect to dashboard
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        email    = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        # --- Server-side validation ---
        if not email:
            flash('Please enter your email address.', 'error')
            return render_template('login.html')

        if not password:
            flash('Please enter your password.', 'error')
            return render_template('login.html')

        # Query database for user (parameterized query prevents SQL injection)
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ?', (email,)
        ).fetchone()
        conn.close()

        if user is None:
            flash('Invalid email or password. Please try again.', 'error')
            return render_template('login.html')

        # Verify hashed password
        if not check_password_hash(user['password'], password):
            flash('Invalid email or password. Please try again.', 'error')
            return render_template('login.html')

        # --- Login successful ---
        session['user_id']  = user['id']
        session['user_name'] = user['name']
        session['user_email'] = user['email']
        flash(f'Welcome back, {user["name"]}! You have logged in successfully.', 'success')
        return redirect(url_for('dashboard'))

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    """
    Protected dashboard route. Only accessible when the user is logged in.
    If not authenticated, redirect to login page with an error message.
    """
    if 'user_id' not in session:
        flash('Please log in first to access the dashboard.', 'error')
        return redirect(url_for('login'))

    return render_template(
        'dashboard.html',
        user_name=session.get('user_name', 'User')
    )


@app.route('/logout')
def logout():
    """
    Log the user out by clearing the session and redirecting to login page.
    """
    session.clear()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('login'))


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    init_db()                     # Create DB + seed test user
    app.run(debug=True)          # Run the development server