# Secure Login Application

A complete, modern login authentication system built with **Flask**, **SQLite**, **HTML5**, and **CSS3**. Features secure password hashing, session management, SQL injection protection, and a responsive professional UI.

---

## Features

- **Secure Authentication** — Passwords hashed with Werkzeug, session-based login, SQL injection protection via parameterized queries
- **Modern UI** — Centered login card, gradient background, smooth animations, soft shadows, rounded corners, Inter font
- **Responsive Design** — Fully mobile-friendly with dedicated breakpoints at 768px and 480px
- **Client & Server Validation** — Real-time form validation in JavaScript + server-side validation in Flask
- **Flash Messages** — Animated success/error notifications with auto-dismiss
- **Protected Dashboard** — Welcome page with user avatar, stats cards, and activity feed
- **Show/Hide Password** — Toggle button for password visibility
- **Remember Me** — Custom-styled checkbox
- **Forgot Password** — Placeholder link for future implementation

---

## Project Structure

```
login-page/
├── app.py                 # Flask application (routes, auth, DB)
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── templates/
│   ├── login.html         # Login page template
│   └── dashboard.html     # Dashboard page template
├── static/
│   ├── css/
│   │   └── style.css      # Complete stylesheet
│   └── images/            # Static images (placeholder)
└── users.db               # SQLite database (auto-created)
```

---

## Setup Instructions

### Prerequisites

- Python 3.7 or higher installed on your system
- `pip` (Python package installer)

### Step 1: Clone or Download the Project

```bash
# Navigate to the project directory
cd login-page
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- **Flask** — Web framework
- **Werkzeug** — Password hashing utilities (comes with Flask)

### Step 3: Run the Application

```bash
python app.py
```

The server will start at: **http://127.0.0.1:5000**

---

## Usage

### Default Test Credentials

| Field    | Value                |
|----------|----------------------|
| Email    | admin@example.com    |
| Password | password123          |

### Login Flow

1. Open `http://127.0.0.1:5000` in your browser
2. Enter the email and password above
3. Click **Sign In**
4. You will be redirected to the **Dashboard**
5. Click **Logout** to end the session

### Attempting Invalid Login

- Enter wrong credentials → Red error flash message
- Leave fields empty → Client-side validation stops submission + server-side check
- The error message does **not** reveal whether the email exists (security best practice)

---

## Security Features

- **Password Hashing** — `generate_password_hash()` with default pbkdf2:sha256
- **Parameterized Queries** — All SQL queries use `?` placeholders (prevents SQL injection)
- **Session-Based Auth** — Flask signed cookies for session management
- **Protected Routes** — `/dashboard` redirects to login if not authenticated
- **Input Validation** — Both client-side (JavaScript) and server-side (Flask)
- **Generic Error Messages** — "Invalid email or password" does not reveal which was wrong

---

## Customization

### Changing the Secret Key

Edit `app.py` and replace the `SECRET_KEY`:

```python
app.config['SECRET_KEY'] = 'your-random-secret-here'
```

For production, generate a strong key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Adding New Users

You can register new users by modifying `init_db()` in `app.py`, or by implementing a registration route.

---

## Database

The application uses **SQLite** (`users.db`), which is automatically created on first run.

**Users table schema:**

| Column   | Type    | Description        |
|----------|---------|--------------------|
| id       | INTEGER | Primary key (auto) |
| name     | TEXT    | User's full name   |
| email    | TEXT    | Unique email       |
| password | TEXT    | Hashed password    |

---

## Technologies Used

- **Python 3** + Flask (backend)
- **SQLite** (database)
- **HTML5** (templates with Jinja2)
- **CSS3** with custom properties (responsive design)
- **JavaScript** (client-side validation, UI interactions)
- **Google Fonts** (Inter typeface)

---

## License

This project is provided for educational and demonstration purposes.