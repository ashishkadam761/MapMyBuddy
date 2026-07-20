from flask import Blueprint, flash, redirect, session, render_template, request, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User
from extensions import db

auth = Blueprint("auth", __name__)

# ---------------- SIGNUP ----------------
@auth.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        age = request.form["age"]
        travel_style = request.form["travel_style"]
        budget = request.form["budget"]
        interests = request.form["interests"]

        # Check if username already exists
        existing_username = User.query.filter_by(username=username).first()
        if existing_username:
            flash("Username already taken! Please choose another.", "error")
            return redirect(url_for("auth.signup"))

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered!", "error")
            return redirect(url_for("auth.signup"))

        # Create new user with hashed password
        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            age=age,
            travel_style=travel_style,
            budget=budget,
            interests=interests,
            profile_image="default.jpg"
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Signup successful!", "success")
        return redirect(url_for("auth.login"))

    return render_template("signup.html")


# ---------------- LOGIN ----------------
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            session["user_id"] = user.id
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password!", "error")
            return redirect(url_for("auth.login"))

    return render_template("login.html")


# ---------------- LOGOUT ----------------
@auth.route("/logout")
def logout():
    session.pop("user_id", None)
    return redirect(url_for("home"))