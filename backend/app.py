from flask import Flask, jsonify, request, send_from_directory

import json
import os

from flask_cors import CORS

from services.classifier import classify_issue
from services.duplicate_detector import detect_duplicate
from services.rag_engine import get_answer


# static_folder tells Flask where your website files (frontend) are
app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

ISSUES_FILE = os.path.join(os.path.dirname(__file__), "issues.json")


# HOME ROUTE - shows your website
@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


# HEALTH CHECK ROUTE
@app.route("/api/health")
def health():
    return jsonify({
        "connected": True,
        "message": "Frontend can communicate with backend!"
    })


# GET ALL ISSUES
@app.route("/api/issues", methods=["GET"])
def get_issues():

    if os.path.exists(ISSUES_FILE):
        with open(ISSUES_FILE, "r") as file:
            issues = json.load(file)
    else:
        issues = []

    updated = False

    # CLASSIFY OLDER ISSUES WITH MISSING PRIORITY
    for issue in issues:

        if not issue.get("priority") or issue.get("priority") == "Not classified":

            classification = classify_issue(
                issue.get("title", ""),
                issue.get("description", "")
            )

            issue["priority"] = classification["priority"]
            updated = True

    # SAVE UPDATED ISSUE DATA
    if updated:
        with open(ISSUES_FILE, "w") as file:
            json.dump(issues, file, indent=4)

    return jsonify(issues)


# SUBMIT A NEW ISSUE
@app.route("/api/issues", methods=["POST"])
def submit_issue():

    issue = request.get_json()

    if not issue:
        return jsonify({
            "success": False,
            "message": "No issue data received"
        }), 400

    # LOAD EXISTING ISSUES
    if os.path.exists(ISSUES_FILE):
        with open(ISSUES_FILE, "r") as file:
            issues = json.load(file)
    else:
        issues = []

    # AUTOMATIC CLASSIFICATION
    classification = classify_issue(
        issue.get("title", ""),
        issue.get("description", "")
    )

    issue["category"] = classification["category"]
    issue["priority"] = classification["priority"]

    # DUPLICATE ISSUE DETECTION
    duplicate_result = detect_duplicate(
        issue,
        issues
    )

    issue["is_duplicate"] = duplicate_result["duplicate"]
    issue["similar_issue_id"] = duplicate_result["similar_issue_id"]

    # ASSIGN UNIQUE ID
    issue["id"] = max(
        [old_issue.get("id", 0) for old_issue in issues],
        default=0
    ) + 1

    # SET DEFAULT STATUS
    issue["status"] = "Pending"

    # SAVE ISSUE
    issues.append(issue)

    with open(ISSUES_FILE, "w") as file:
        json.dump(issues, file, indent=4)

    print("New Issue Saved:", issue)
    print("Duplicate Detection:", duplicate_result)

    return jsonify({
        "success": True,
        "message": "Issue saved successfully!",
        "received_issue": issue,
        "duplicate_detection": duplicate_result
    }), 201


# UPDATE ISSUE STATUS
@app.route("/api/issues/<int:issue_id>/status", methods=["PUT"])
def update_issue_status(issue_id):

    data = request.get_json() or {}

    new_status = data.get("status", "")

    allowed_statuses = ["Pending", "In Progress", "Resolved"]

    if new_status not in allowed_statuses:
        return jsonify({
            "success": False,
            "message": "Invalid status"
        }), 400

    if os.path.exists(ISSUES_FILE):
        with open(ISSUES_FILE, "r") as file:
            issues = json.load(file)
    else:
        issues = []

    for issue in issues:

        if issue.get("id") == issue_id:

            issue["status"] = new_status

            with open(ISSUES_FILE, "w") as file:
                json.dump(issues, file, indent=4)

            return jsonify({
                "success": True,
                "message": "Issue status updated successfully!",
                "updated_issue": issue
            })

    return jsonify({
        "success": False,
        "message": "Issue not found"
    }), 404


# ==========================================
# CAMPUS KNOWLEDGE ASSISTANT API
# ==========================================

@app.route("/api/assistant", methods=["POST"])
def campus_assistant():

    data = request.get_json()

    if not data or not data.get("question"):

        return jsonify({
            "success": False,
            "message": "Please enter a question."
        }), 400

    answer = get_answer(data["question"])

    return jsonify({
        "success": True,
        "answer": answer
    })


# RUN FLASK SERVER (only used on your own laptop)
if __name__ == "__main__":
    app.run(debug=True, port=5000)