from flask import Flask, render_template, request, jsonify
import chatbot_logic  # ✅ Correct file name

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    data = request.get_json()
    user_input = data.get("message", "")
    if not user_input.strip():
        return jsonify({"reply": "Please type something 😊"})
    
    # ✅ Use the function from chatbot_logic.py
    response = chatbot_logic.get_response(user_input)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
