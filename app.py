
import os
import sys
import logging
import mysql.connector

from dotenv import load_dotenv
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.middleware.proxy_fix import ProxyFix

load_dotenv()

# Configure application logging to stdout for Docker
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    stream=sys.stdout,
    force=True
)

# Initialize Flask application
app = Flask(__name__)

# Load secret key from environment
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is not configured")

# Trust HTTPS information forwarded by the local Nginx reverse proxy.
# Nginx must be the only trusted proxy in this configuration.
app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1,
    x_proto=1
)

# Secure session cookie configuration
app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)


# Add security headers to application responses
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    if request.is_secure:
        response.headers["Strict-Transport-Security"] = (
            "max-age=31536000"
        )

    return response


# Database connection
def get_db_connection():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
    except mysql.connector.Error:
        app.logger.exception("Database connection failed")
        raise


# Login
@app.route("/")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                "SELECT id, name, email, password FROM users WHERE email = %s",
                (email,)
            )
            user = cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            app.logger.info("User login successful")
            return redirect(url_for("dashboard"))

        app.logger.warning("Failed login attempt")
        flash("Invalid email or password.")

    return render_template("login.html")


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please complete all fields.")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return render_template("register.html")

        hashed_password = generate_password_hash(password)

        connection = get_db_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                (name, email, hashed_password)
            )
            connection.commit()
            app.logger.info("New user registration successful")
            flash("Registration successful. Please log in.")
            return redirect(url_for("login"))

        except mysql.connector.IntegrityError:
            connection.rollback()
            app.logger.warning("Registration rejected: duplicate email")
            flash("This email is already registered.")

        finally:
            cursor.close()
            connection.close()

    return render_template("register.html")


# Dashboard
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        app.logger.warning("Unauthenticated dashboard access attempt")
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session.get("user_name")
    )


# Logout
@app.route("/logout")
def logout():
    session.clear()
    app.logger.info("User logged out")
    flash("You have logged out successfully.")
    return redirect(url_for("login"))


# Application entry point
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
