# app.py
# This is a simple Python web application using the Flask framework.

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    """
    This function handles requests to the root URL and returns a JSON response.
    """
    return jsonify({"message": "Hello, I am wilson and this is from the Docker container!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)