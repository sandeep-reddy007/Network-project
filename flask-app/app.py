from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello! Flask is communicating with Nginx!"

app.run(host="0.0.0.0", port=5000)