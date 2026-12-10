import os
import secrets

from flask import Flask, render_template, request, redirect, url_for, session
from database.database import initialize_database, verify_user

app = Flask(__name__)
@app.before_request
def protect_demo():
    if request.path.startswith("/static/"):
        return None

    auth = request.authorization

    demo_user = os.environ.get("DEMO_USER")
    demo_password = os.environ.get("DEMO_PASSWORD")

    if not demo_user or not demo_password:
        return "Demo access is not configured.", 503

    if not auth or auth.username != demo_user or auth.password != demo_password:
        return (
            "Authentication required",
            401,
            {"WWW-Authenticate": 'Basic realm="Marvel Bank Demo"'}
        )
# Secure random secret key for session management


app.secret_key = os.environ.get("SECRET_KEY", secrets.token_hex(32))

# Initialize database
initialize_database()


@app.route("/")
def home():
    return redirect(url_for("login"))



@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if verify_user(username, password):

            session.clear()

            session["username"] = username
            return redirect(url_for("verify_2fa"))

        else:
            return render_template(
                "login.html",
                error="Invalid username or password"
            )

    return render_template("login.html")


@app.route("/verify-2fa", methods=["GET", "POST"])
def verify_2fa():

    if "username" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        otp = request.form["otp"]

        if otp == "123456":
            session["two_factor_verified"] = True
            return redirect(url_for("dashboard"))

        else:
            return render_template("verify_2fa.html", error="Invalid OTP")

    return render_template("verify_2fa.html")


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("login"))

    # Intentionally vulnerable: missing 2FA verification check

    if not session.get("two_factor_verified"):
        session["lab_solved"] = True

    return render_template(
        "dashboard.html",
        username=session["username"],
        lab_solved=session.get("lab_solved", False)
    )

@app.route("/solution")
def solution():

    if not session.get("lab_solved"):
        return redirect(url_for("login"))

    return render_template("solution.html")
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
