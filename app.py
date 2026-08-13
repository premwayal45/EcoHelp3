from flask import Flask, jsonify, render_template

app = Flask(__name__)


# Route to serve the main HTML page
@app.route("/")
def home():
    return render_template("index.html")


# API endpoint that JavaScript can call
@app.route("/api/data", methods=["GET"])
def get_data():
    return jsonify(
        {"message": "Hello from the Python backend!", "status": "success"}
    )


if __name__ == "__main__":
    app.run(debug=True)