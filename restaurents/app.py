from flask import Flask, render_template, request, jsonify
from database import initialize_database
from chatbot import get_response

app = Flask(__name__)

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"response": "Please enter a message."})

        response = get_response(message)

        return jsonify({"response": response})

    except Exception as e:
        print("Chatbot error:", e)
        return jsonify({"response": "An error occurred: " + str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)