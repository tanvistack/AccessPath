
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
import sqlite3
from api.routes_api import routes_api
from api.community_api import community_api
app = Flask(__name__)
app.secret_key = "accesspath_secret_key_2026"
# Register route calculation API
app.register_blueprint(routes_api)
app.register_blueprint(community_api)


# PAGE 1 - Welcome
@app.route("/")
def welcome():
    return render_template("welcome.html")


# PAGE 2 - Login / Sign Up

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM Users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        conn.close()

        if user and user["password_hash"] and check_password_hash(
            user["password_hash"], password
        ):
            session["user_id"] = user["user_id"]
            session["user_name"] = user["name"]
            session["email"] = user["email"]

            flash("Login successful!", "success")
            return redirect(url_for("home"))

        flash("Invalid email or password.", "error")
        return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("Please fill in all fields.")
            return redirect(url_for("signup"))

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("signup"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("signup"))

        password_hash = generate_password_hash(password)

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Users (name, email, password_hash)
                VALUES (?, ?, ?)
            """, (name, email, password_hash))

            conn.commit()
            conn.close()

            flash("Account created successfully. Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            conn.close()
            flash("This email is already registered.")
            return redirect(url_for("signup"))

        except sqlite3.Error as error:
            conn.close()
            flash("Registration error: " + str(error))
            return redirect(url_for("signup"))

    return render_template("signup.html")


# PAGE 3 - Home / Route Planner
@app.route("/home")
def home():
    return render_template("home.html")


# PAGE 4 - Route Results
@app.route("/route-results")
def route_results():
    return render_template("route_results.html")


# PAGE 5 - Community Reports
@app.route("/community-reports")
def community_reports():
    return render_template("community_reports.html")


# PAGE 6 - My Profile


@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT Users.*,
               AccessibilityProfiles.profile_name,
               AccessibilityProfiles.avoid_stairs,
               AccessibilityProfiles.prefer_ramps,
               AccessibilityProfiles.avoid_uneven_surface,
               AccessibilityProfiles.avoid_steep_paths
        FROM Users
        LEFT JOIN AccessibilityProfiles
        ON Users.profile_id = AccessibilityProfiles.profile_id
        WHERE Users.user_id = ?
    """, (session["user_id"],))

    user = cursor.fetchone()

    cursor.execute("""
        SELECT profile_id, profile_name
        FROM AccessibilityProfiles
    """)

    profiles = cursor.fetchall()
    conn.close()

    if user is None:
        session.clear()
        return redirect(url_for("login"))

    return render_template(
        "profile.html",
        user=user,
        profiles=profiles
    )


@app.route("/update-profile", methods=["POST"])
def update_profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    profile_id = request.form.get("profile_id")

    if not profile_id:
        flash("Please select an accessibility profile.")
        return redirect(url_for("profile"))

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Users
        SET profile_id = ?
        WHERE user_id = ?
    """, (profile_id, session["user_id"]))

    conn.commit()
    conn.close()

    flash("Accessibility profile updated successfully!")
    return redirect(url_for("profile"))


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out successfully.")
    return redirect(url_for("login"))


@app.route("/check-locations")
def check_locations():
    conn = sqlite3.connect("database/accesspath.db")
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(Locations)")
    columns = cursor.fetchall()

    cursor.execute("SELECT * FROM Locations")
    rows = cursor.fetchall()
    cursor.execute("PRAGMA table_info(CommunityReports)")
    report_columns = cursor.fetchall()
    conn.close()

    return f"""
    <h2>Locations Table</h2>
    <pre>{columns}</pre>
    <h2>CommunityReports Table</h2>
    <pre>{report_columns}</pre>
    """
@app.route("/api/recent-reports")
def recent_reports():
    import sqlite3
    from pathlib import Path
    from flask import jsonify

    db_path = Path(__file__).resolve().parent / "database" / "accesspath.db"

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            CommunityReports.report_id,
            CommunityReports.report_type,
            CommunityReports.description,
            CommunityReports.status,
            CommunityReports.created_at,
            Locations.name AS location
        FROM CommunityReports
        JOIN Locations
        ON CommunityReports.location_id = Locations.location_id
        ORDER BY CommunityReports.report_id DESC
    """)

    reports = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return jsonify(reports)
DATABASE_PATH = "database/accesspath.db"

def ensure_password_column():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(Users)")
    columns = [row[1] for row in cursor.fetchall()]

    if "password_hash" not in columns:
        cursor.execute(
            "ALTER TABLE Users ADD COLUMN password_hash TEXT"
        )

    conn.commit()
    conn.close()


ensure_password_column()
if __name__ == "__main__":
    app.run(debug=True)
