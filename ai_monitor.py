from flask import Blueprint, render_template
from database.mongo import get_db
from ai.detector import detect_anomalies

ai_bp = Blueprint("ai", __name__, url_prefix="/ai")
db = get_db()

@ai_bp.route("/monitor")
def ai_monitor():
    transactions = list(db.transactions.find({"status": "Mined"}))

    analyzed = detect_anomalies(transactions)

    return render_template("ai_monitor.html", transactions=analyzed)
