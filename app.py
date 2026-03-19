from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_text = request.json['text']
    return jsonify({"response": "Hello, you said: " + user_text})

if __name__ == "__main__":
    app.run(debug=True)
    