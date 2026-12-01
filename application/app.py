
from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "CloudPay",
        "timestamp": datetime.utcnow().isoformat()
    }), 200


# Application information
@app.route("/api/info")
def info():
    return jsonify({
        "application": "CloudPay Payment Management",
        "version": "1.0.0",
        "environment": "development",
        "status": "running"
    })


# Sample transactions
@app.route("/api/transactions")
def transactions():
    data = [
        {
            "id": 101,
            "customer": "John",
            "amount": 5000,
            "status": "Success"
        },
        {
            "id": 102,
            "customer": "David",
            "amount": 2500,
            "status": "Pending"
        },
        {
            "id": 103,
            "customer": "Alex",
            "amount": 7500,
            "status": "Success"
        }
    ]

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
