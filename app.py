import os
from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

visitors = 0

@app.route("/")
def home():
    global visitors
    visitors += 1
    return render_template("index.html")

@app.route("/time")
def time():
    return jsonify(time=datetime.now().strftime("%I:%M:%S %p"))

@app.route("/visitors")
def visitors_count():
    return jsonify(count=visitors)

@app.route("/yes")
def yes():
    return jsonify(status="accepted")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
