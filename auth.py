# routes/auth.py

from flask import Blueprint, render_template, request, redirect, url_for, session
from database.mongo import get_db
from models.wallet import generate_wallet
import hashlib

auth_bp = Blueprint("auth", __name__)
db = get_db()

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = hashlib.sha256(request.form["password"].encode()).hexdigest()

        if db.users.find_one({"email": email}):
            return "User already exists"

        wallet = generate_wallet()

        db.users.insert_one({
            "username": username,
            "email": email,
            "password": password,
            "wallet": wallet
        })

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = hashlib.sha256(request.form["password"].encode()).hexdigest()

        user = db.users.find_one({"email": email, "password": password})

        if user:
            session["user_id"] = str(user["_id"])
            return redirect(url_for("dashboard"))

        return "Invalid login credentials"

    return render_template("login.html")
