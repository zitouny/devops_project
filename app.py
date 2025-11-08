# app.py

import datetime
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return f"<h1>Welcome to the DevOps Web Server</h1><p>Time: {datetime.datetime.now()}</p>"

if __name__ == "__main__":
    # Bind to 0.0.0.0 so the container exposes it to the host
    app.run(host="0.0.0.0", port=5000)

