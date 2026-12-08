
from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary storage
feedback_list = []

# Home route
@app.route("/", methods=["GET"])
def home():
    return "Student Feedback Backend is Running!"

# Submit feedback
@app.route("/submit", methods=["POST"])
def submit_feedback():
    data = request.json

    feedback = {
        "name": data["name"],
        "department": data["department"],
        "rating": data["rating"],
        "comments": data["comments"]
    }

    feedback_list.append(feedback)

    return jsonify({
        "message": "Feedback submitted successfully!"
    })

# Get all feedback
@app.route("/feedback", methods=["GET"])
def get_feedback():
    return jsonify(feedback_list)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
