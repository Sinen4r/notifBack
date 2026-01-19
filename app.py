# app.py - Notification Service
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
CORS(app)

# Configuration via environment variables
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.example.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))
SMTP_USER = os.environ.get("SMTP_USER", "sinenskander@gmail.com")
SMTP_PASS = os.environ.get("SMTP_PASS", "iwox yhrm ychc imol")
FROM_EMAIL = os.environ.get("FROM_EMAIL", SMTP_USER)

@app.route("/notify/email", methods=["POST"])
def send_email_notification():
    """
    Send email notification.
    JSON body:
    {
        "to": "recipient@example.com",
        "subject": "Feedback received",
        "message": "Your feedback has been received."
    }
    """
    data = request.get_json()
    to_email = data.get("to")
    subject = data.get("subject")
    message_body = data.get("message")

    if not all([to_email, subject, message_body]):
        return jsonify({"error": "Missing fields: 'to', 'subject', 'message'"}), 400

    # Create email
    msg = MIMEText(message_body)
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL
    msg["To"] = to_email

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(FROM_EMAIL, [to_email], msg.as_string())

        return jsonify({"status": "success", "to": to_email}), 200

    except Exception as e:
        return jsonify({"status": "failed", "error": str(e)}), 500


@app.route("/notify/log", methods=["POST"])
def log_notification():
    """
    Just logs a notification (useful for testing without sending real email)
    JSON body:
    {
        "to": "recipient@example.com",
        "subject": "Feedback received",
        "message": "Your feedback has been received."
    }
    """
    data = request.get_json()
    print("Notification:", data)
    return jsonify({"status": "logged"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081, debug=False)
