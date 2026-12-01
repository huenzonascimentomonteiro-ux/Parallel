from flask import Flask, render_template, request, jsonify
import backend as aip

app = Flask(__name__)

# Send index.html when people acess main root of my website
@app.route("/")
def home():
    return render_template("index.html")

# Receiver text string from script.js
@app.route("/generate", methods=["POST"])
def get_text():
    data = request.get_json()
    text = data["text"]

    # Use text in generate_content()
    result = aip.generate_content(text)

    # Send generated text back for script.js
    return jsonify({"result": result})
    
# Run app
if __name__ == "__main__":
    app.run(debug=True)