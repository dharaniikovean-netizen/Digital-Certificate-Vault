from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "Backend Running Successfully"


@app.route("/reminders")
def reminders():
    data = [
        {
            "case_id": 101,
            "department": "Police",
            "status": "Pending",
            "message": "Investigation deadline is tomorrow",
        },
        {
            "case_id": 102,
            "department": "Forensic",
            "status": "Pending",
            "message": "Forensic report pending",
        },
    ]
    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)