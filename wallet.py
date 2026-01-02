# models/wallet.py

import hashlib
import secrets

def generate_wallet():
    """
    Generates a demo public-private key pair and wallet address.
    (Academic purpose – simplified)
    """

    private_key = secrets.token_hex(32)   # random 256-bit key
    public_key = hashlib.sha256(private_key.encode()).hexdigest()

    wallet_address = "0x" + hashlib.sha256(public_key.encode()).hexdigest()[:16]

    wallet = {
        "public_key": public_key,
        "private_key": private_key,
        "wallet_address": wallet_address,
        "balance": 1000   # demo coins
    }

    return wallet
# wallet.py
