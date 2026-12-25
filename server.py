import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from google import genai
from google.genai import types

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    knowledge = data.get("knowledge", "")
    history = data.get("history", "")
    user_message = data.get("message", "")

    bot_rules = f"""
    You are a helpful AI customer support assistant.
    Answer questions using ONLY the business knowledge provided below.
    Keep your answers friendly, short, and helpful.
    Use the conversation history to understand follow-up replies like "yes" or "I sent it".

    BUSINESS KNOWLEDGE:
    {knowledge}

    CONVERSATION HISTORY:
    {history}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message,
        config=types.GenerateContentConfig(system_instruction=bot_rules)
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
