from flask import Flask
app=Flask(__name__)

@app.route("/hello")
def hello():
    print("hello")
    return f"hello"


if __name__ == "__main__":
    app.run()