import requests

response = requests.get("https://www.google.com")
print(response.status_code)
print(response.text[:200])   # print first 200 characters

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

if __name__ == "__main__":
    app.run(debug=True)
