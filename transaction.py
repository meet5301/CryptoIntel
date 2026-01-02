from flask import Blueprint, request, redirect, url_for, session, render_template
from bson.objectid import ObjectId
from database.mongo import get_db
from models.blockchain_instance import blockchain
import time

transaction_bp = Blueprint("transaction", __name__, url_prefix="/transaction")
db = get_db()

@transaction_bp.route("/send", methods=["GET", "POST"])
def send_transaction():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        sender_id = ObjectId(session["user_id"])
        receiver = request.form["receiver"]
        amount = int(request.form["amount"])

        sender = db.users.find_one({"_id": sender_id})

        if not sender:
            return "Sender not found (session error)"

        receiver_user = db.users.find_one(
            {"wallet.wallet_address": receiver}
        )

        if not receiver_user:
            return "Receiver wallet not found"

        if sender["wallet"]["balance"] < amount:
            return "Insufficient balance"

        # Balance update
        db.users.update_one(
            {"_id": sender_id},
            {"$inc": {"wallet.balance": -amount}}
        )

        db.users.update_one(
            {"wallet.wallet_address": receiver},
            {"$inc": {"wallet.balance": amount}}
        )

        # Insert transaction
        db.transactions.insert_one({
    "sender": sender["wallet"]["wallet_address"],
    "receiver": receiver,
    "amount": amount,
    "status": "Completed",
    "timestamp": time.time()
})


        # 🔥 AUTO-MINING
        pending = list(db.transactions.find({"status": "Completed"}))
        clean = []
        for tx in pending:
            tx["_id"] = str(tx["_id"])
            clean.append(tx)

        if clean:
            blockchain.add_block(clean)
            db.transactions.update_many(
                {"status": "Completed"},
                {"$set": {"status": "Mined"}}
            )

        return redirect(url_for("dashboard"))

    return render_template("transaction.html")
