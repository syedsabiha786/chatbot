from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# ✅ Store your OpenRouter API Key securely
OPENROUTER_API_KEY = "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"

# OpenRouter endpoint
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.json.get("message", "")

    # Prepare request for OpenRouter
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-3.5-turbo",   # you can switch models here
        "messages": [
            {"role": "system", "content": "You are a helpful and friendly chatbot assistant with a professional tone."},
            {"role": "user", "content": user_input}
        ]
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        bot_message = data["choices"][0]["message"]["content"]
    except Exception as e:
        bot_message = "I apologize, but I'm experiencing technical difficulties at the moment. Please try again shortly."

    return jsonify({"response": bot_message})

if __name__ == "__main__":
    app.run(debug=True)
