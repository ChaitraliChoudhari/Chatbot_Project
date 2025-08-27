from flask import Flask, request, jsonify
from flask_cors import CORS   # ✅ import CORS

app = Flask(__name__)
CORS(app)  # ✅ allow all origins

def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input:
        return "Hello! How can I help you?"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day."
    elif "your name" in user_input:
        return "I am a Python chatbot."
    else:
        return "Sorry, I didn’t understand that."

@app.route("/get", methods=["POST"])
def get_response():
    data = request.get_json()
    print("Received:", data)
    user_input = data.get("msg")
    reply = chatbot_response(user_input)
    print("Reply:", reply)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
