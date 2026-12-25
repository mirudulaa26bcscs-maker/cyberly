import os
import re
import sqlite3
from collections import defaultdict
from flask import Flask, flash, g, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from init_db import DB_PATH, init_database

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("CYBERLY_SECRET_KEY", "dev-cyberly-change-in-production")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query_projects(search="", category="", difficulty=""):
    db = get_db()
    sql = """
        SELECT p.*, c.name AS category_name
        FROM projects p
        JOIN categories c ON p.category_id = c.id
        WHERE 1=1
    """
    params = []

    if search:
        like = f"%{search}%"
        sql += " AND (p.title LIKE ? OR p.description LIKE ? OR p.technologies LIKE ? OR p.scope LIKE ?)"
        params.extend([like, like, like, like])

    if category and category.isdigit():
        sql += " AND p.category_id = ?"
        params.append(int(category))

    if difficulty in ("Beginner", "Intermediate", "Advanced"):
        sql += " AND p.difficulty = ?"
        params.append(difficulty)

    sql += " ORDER BY p.id ASC"
    return db.execute(sql, params).fetchall()


@app.route("/")
def index():
    db = get_db()
    total_projects = db.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
    total_categories = db.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
    total_resources = db.execute("SELECT COUNT(*) FROM learning_resources").fetchone()[0]

    categories = db.execute("""
        SELECT c.*, COUNT(p.id) AS project_count
        FROM categories c
        LEFT JOIN projects p ON c.id = p.category_id
        GROUP BY c.id
        ORDER BY c.id ASC
    """).fetchall()

    featured_projects = db.execute("""
        SELECT p.*, c.name AS category_name
        FROM projects p
        JOIN categories c ON p.category_id = c.id
        WHERE p.is_featured = 1
        ORDER BY p.id ASC
        LIMIT 6
    """).fetchall()

    recent_projects = db.execute("""
        SELECT p.*, c.name AS category_name
        FROM projects p
        JOIN categories c ON p.category_id = c.id
        WHERE p.is_recent = 1
        ORDER BY p.id DESC
        LIMIT 3
    """).fetchall()

    return render_template(
        "index.html",
        total_projects=total_projects,
        total_categories=total_categories,
        total_resources=total_resources,
        categories=categories,
        featured_projects=featured_projects,
        recent_projects=recent_projects,
    )


@app.route("/projects")
def projects():
    db = get_db()
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    difficulty = request.args.get("difficulty", "").strip()

    categories = db.execute("SELECT * FROM categories ORDER BY id ASC").fetchall()
    matched = query_projects(q, category, difficulty)

    return render_template(
        "projects.html",
        projects=matched,
        categories=categories,
        query=q,
        selected_category=category,
        selected_difficulty=difficulty,
    )


@app.route("/api/projects")
def api_projects():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    difficulty = request.args.get("difficulty", "").strip()

    matched = query_projects(q, category, difficulty)
    return jsonify({"projects": [dict(row) for row in matched]})


@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    db = get_db()
    project = db.execute("""
        SELECT p.*, c.name AS category_name
        FROM projects p
        JOIN categories c ON p.category_id = c.id
        WHERE p.id = ?
    """, (project_id,)).fetchone()

    if project is None:
        flash("Project not found.", "error")
        return redirect(url_for("projects"))

    related = db.execute("""
        SELECT p.*, c.name AS category_name
        FROM projects p
        JOIN categories c ON p.category_id = c.id
        WHERE p.category_id = ? AND p.id != ?
        ORDER BY p.id ASC
        LIMIT 3
    """, (project["category_id"], project_id)).fetchall()

    return render_template("project_detail.html", project=project, related_projects=related)


@app.route("/resources")
def resources():
    db = get_db()
    rows = db.execute("SELECT * FROM learning_resources ORDER BY id ASC").fetchall()
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["section"]].append(row)
    return render_template("resources.html", grouped_resources=dict(grouped))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/auth")
def auth():
    mode = request.args.get("mode", "login")
    return render_template("auth.html", mode=mode)


@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if len(name) < 2:
        flash("Please enter a valid name (at least 2 characters).", "error")
        return redirect(url_for("auth", mode="register"))
    if not EMAIL_RE.match(email):
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("auth", mode="register"))
    if len(password) < 6:
        flash("Password must be at least 6 characters long.", "error")
        return redirect(url_for("auth", mode="register"))

    db = get_db()
    existing = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
    if existing:
        flash("An account with that email already exists.", "error")
        return redirect(url_for("auth", mode="login"))

    password_hash = generate_password_hash(password)
    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name, email, password_hash),
    )
    db.commit()

    session["user_id"] = cursor.lastrowid
    session["user_name"] = name
    flash("Account created successfully! Welcome to CYBERLY.", "success")
    return redirect(url_for("index"))


@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if not EMAIL_RE.match(email) or not password:
        flash("Please provide a valid email and password.", "error")
        return redirect(url_for("auth", mode="login"))

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Invalid email or password.", "error")
        return redirect(url_for("auth", mode="login"))

    session["user_id"] = user["id"]
    session["user_name"] = user["name"]
    flash(f"Welcome back, {user['name']}!", "success")
    return redirect(url_for("index"))


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out securely.", "info")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_database()
    app.run(debug=True, host="127.0.0.1", port=5000)
