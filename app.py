from flask import Flask, render_template, request, jsonify, Response, stream_with_context
from chatbot.ai import get_ai_response
import json

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        # Always use non-streaming for reliability
        response = get_ai_response(user_message, stream=False)
        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True)