def extract_features(transactions):
    features = []
    for tx in transactions:
        features.append([
            tx.get("amount", 0),
            tx.get("timestamp", 0)
        ])
    return features
