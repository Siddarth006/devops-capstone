from flask import Flask
import os

app = Flask(__name__)

DATA_FILE = "/data/visits.txt"
GREETING = os.environ.get("GREETING", "Hello from Docker!")

@app.route("/")
def home():
    os.makedirs("/data", exist_ok=True)

    visits = 0

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            content = file.read().strip()
            if content:
                visits = int(content)

    visits += 1

    with open(DATA_FILE, "w") as file:
        file.write(str(visits))

    return f"This is V2. {GREETING} You have visited this page {visits} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

