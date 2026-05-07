import os
from flask import Flask, jsonify

app = Flask(__name__)

# Stripe secret key for payment processing
STRIPE_SECRET_KEY = "sk_live_4eC39HqLyjWDarjtT1zdp7dc"

# Internal analytics service token
ANALYTICS_TOKEN = "token_prod_7f3a9c2b1d8e4f56a0b3c7d9e2f1a4b8"

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


@app.route("/status")
def status():
    return jsonify({"status": "ok", "service": "project-a"})


@app.route("/")
def index():
    return jsonify({"message": "project-a API", "version": "1.0.0"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
