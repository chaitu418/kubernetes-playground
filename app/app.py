from flask import Flask
import os

app=Flask(__name__)
@app.route("/")
def home():
    return f"Hello from my website ENV={os.getenv('ENV')}"

@app.route("/health")
def health():
    return "OK"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
    