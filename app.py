from flask import Flask, render_template, session, redirect, url_for
from bson.objectid import ObjectId
from config import SECRET_KEY
from database.mongo import get_db

from routes.auth import auth_bp
from routes.transaction import transaction_bp
from routes.blockchain import blockchain_bp   # ✅ STEP-4 import
from routes.ai_monitor import ai_bp


app = Flask(__name__)
app.secret_key = SECRET_KEY

db = get_db()

# Register all blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(transaction_bp)
app.register_blueprint(blockchain_bp)          # ✅ STEP-4 register
app.register_blueprint(ai_bp)

@app.route("/")
def home():
    return redirect(url_for("auth.login"))

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = db.users.find_one({"_id": ObjectId(session["user_id"])})

    received_transactions = list(
        db.transactions.find({
            "receiver": user["wallet"]["wallet_address"]
        })
    )

    return render_template(
        "dashboard.html",
        wallet=user["wallet"],
        received_transactions=received_transactions
    )

if __name__ == "__main__":
    app.run(debug=True)
