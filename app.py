from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import hashlib

app = Flask(__name__)

DATABASE = "crud_app.db"

app.secret_key = "my-secret-key"


# -------------------------
# DATABASE CONNECTION
# -------------------------

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------
# CREATE DATABASE TABLES
# -------------------------

def init_db():

    conn = get_db_connection()

    # Students table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            country TEXT NOT NULL
        )
    """)

    # Users table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# -------------------------
# MD5 PASSWORD
# -------------------------

def md5_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# -------------------------
# HOME PAGE
# -------------------------

@app.route("/")
def index():

    if "username" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students,
        username=session["username"]
    )


# -------------------------
# REGISTER
# -------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        hashed_password = md5_password(password)

        conn = get_db_connection()

        try:

            conn.execute(
                """
                INSERT INTO user (username, password)
                VALUES (?, ?)
                """,
                (username, hashed_password)
            )

            conn.commit()
            conn.close()

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            conn.close()

            return render_template(
                "register.html",
                error="Username already exists."
            )

    return render_template("register.html")


# -------------------------
# LOGIN
# -------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        hashed_password = md5_password(password)

        conn = get_db_connection()

        user = conn.execute(
            """
            SELECT username, password
            FROM user
            WHERE username = ?
            AND password = ?
            """,
            (username, hashed_password)
        ).fetchone()

        conn.close()

        if user:

            session["username"] = user["username"]

            return redirect(url_for("index"))

        else:

            return render_template(
                "login.html",
                error="Invalid username or password."
            )

    return render_template("login.html")


# -------------------------
# LOGOUT
# -------------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# -------------------------
# CREATE STUDENT
# -------------------------

@app.route("/create", methods=["GET", "POST"])
def create():

    if "username" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        name = request.form["name"]
        course = request.form["course"]
        country = request.form["country"]

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO students (name, course, country)
            VALUES (?, ?, ?)
            """,
            (name, course, country)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add.html")


# -------------------------
# EDIT STUDENT
# -------------------------

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    if "username" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    ).fetchone()

    if request.method == "POST":

        name = request.form["name"]
        course = request.form["course"]
        country = request.form["country"]

        conn.execute(
            """
            UPDATE students
            SET name = ?, course = ?, country = ?
            WHERE id = ?
            """,
            (name, course, country, id)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    conn.close()

    return render_template(
        "edit.html",
        student=student
    )


# -------------------------
# DELETE STUDENT
# -------------------------

@app.route("/delete/<int:id>")
def delete(id):

    if "username" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# -------------------------
# RUN APP
# -------------------------

if __name__ == "__main__":
    init_db()
    app.run(debug=True)