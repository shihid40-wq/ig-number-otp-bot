import os
from flask import Flask, render_template, request, jsonify
import requests
from bot import create_bot
from config import WEBHOOK_PATH, WEBHOOK_URL

app = Flask(__name__)

bot, dp = create_bot()
BASE_URL = "https://api.2oo9.cloud/MJWWEIP1WRM/tnevs/@public/api"

API_KEY = os.getenv("VOLTX_API_KEY")

HEADERS = {
    "mauthapi": API_KEY
}
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    print(data)

    return jsonify({"status": "ok"})
@app.route("/get-number", methods=["POST"])
def get_number():
    data = request.get_json()
    rid = data.get("rid")

    response = requests.post(
        f"{BASE_URL}/getnum",
        headers=HEADERS,
        json={"rid": rid}
    )

    return jsonify(response.json())
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
