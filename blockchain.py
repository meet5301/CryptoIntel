from flask import Blueprint, render_template
from database.mongo import get_db
from models.blockchain_instance import blockchain

blockchain_bp = Blueprint("blockchain", __name__, url_prefix="/blockchain")
db = get_db()

@blockchain_bp.route("/mine")
def mine_block():
    pending = list(db.transactions.find({"status": "Completed"}))

    if not pending:
        return "No transactions to mine"

    clean = []
    for tx in pending:
        tx["_id"] = str(tx["_id"])
        clean.append(tx)

    blockchain.add_block(clean)

    db.transactions.update_many(
        {"status": "Completed"},
        {"$set": {"status": "Mined"}}
    )

    return "Block mined successfully"

@blockchain_bp.route("/view")
def view_chain():
    return render_template("blockchain.html", chain=blockchain.chain)
