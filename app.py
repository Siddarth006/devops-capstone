from flask import Flask
import os

app = Flask(__name__)

GREETING = os.environ.get("GREETING", "Hello from Docker!")


@app.route("/")
def home():
    data_dir = os.environ.get("DATA_DIR", "/data")
    os.makedirs(data_dir, exist_ok=True)

    data_file = os.path.join(data_dir, "visits.txt")

    visits = 0

    if os.path.exists(data_file):
        with open(data_file, "r") as file:
            content = file.read().strip()
            if content:
                visits = int(content)

    visits += 1

    with open(data_file, "w") as file:
        file.write(str(visits))

    return f"{GREETING} You have visited this page {visits} times."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
