
import secrets

from flask import Flask, render_template, request, redirect, url_for, session
from database.database import initialize_database, verify_user

app = Flask(__name__)

# Secure random secret key for session management
app.secret_key = secrets.token_hex(32)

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
    app.run(host="127.0.0.1", port=5000, debug=False)
