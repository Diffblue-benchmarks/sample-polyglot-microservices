import json
import time

import requests
from flask import Flask

app = Flask(__name__)

BILL_SERVICE_URL = "http://localhost:8080"


@app.route("/")
def index_handler():
    return json.dumps({"message": "Hello from APP"})


@app.route("/query")
def query_handler():
    time.sleep(0.25)

    result = {
        "message": "Hello, my name is APP microservice. I have received following payload from BILL microservice."
    }

    try:
        response = requests.get(f"{BILL_SERVICE_URL}/", timeout=5)
        result["payload"] = response.text
    except Exception as ex:
        result["payload"] = str(ex)

    return json.dumps(result)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")