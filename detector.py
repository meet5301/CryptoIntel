from ai.features import extract_features
from ai.model import train_model

def detect_anomalies(transactions):
    X = extract_features(transactions)
    model = train_model(X)

    predictions = model.predict(X)

    results = []
    for tx, pred in zip(transactions, predictions):
        tx["ai_status"] = "Suspicious" if pred == -1 else "Normal"
        results.append(tx)

    return results
