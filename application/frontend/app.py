from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://backend:8000"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():

    username = request.form.get("username")
    email = request.form.get("email")
    message = request.form.get("message")

    payload = {
        "username": username,
        "email": email,
        "message": message
    }

    try:

        response = requests.post(
            f"{BACKEND_URL}/events",
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        return """
        <h2>Message sent successfully to Kafka!</h2>
        <a href="/">Go Back</a>
        """

    except Exception as error:

        return f"""
        <h2>Error sending message</h2>
        <p>{error}</p>
        <a href="/">Go Back</a>
        """, 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )