import os
from flask import Flask, render_template, request, jsonify

from bot import create_bot
from config import WEBHOOK_PATH, WEBHOOK_URL

app = Flask(__name__)

bot, dp = create_bot()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    print(data)

    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
