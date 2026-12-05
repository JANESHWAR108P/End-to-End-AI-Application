
import os
import json
import urllib.request
import urllib.error

from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

# Load API key from root .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.1-flash-lite"


def ask_gemini(prompt):

    if not API_KEY:
        return "Error: Gemini API key not found."

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["candidates"][0]["content"]["parts"][0]["text"]

    except urllib.error.HTTPError as e:
        error_message = e.read().decode("utf-8")
        print("Gemini API Error:", error_message)
        return "Gemini API error. Please try again."

    except Exception as e:
        print("Error:", str(e))
        return "Something went wrong."


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Application Backend is Working!"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Server is healthy"
    })


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    answer = ask_gemini(prompt)

    return jsonify({
        "question": prompt,
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)
