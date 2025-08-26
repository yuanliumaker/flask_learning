from flask import Flask,request
app=Flask(__name__)

@app.route("/hello")
def hello():
    # print("hello")
    request.arguments.get("a")
    # return f"hello"
    return a


if __name__ == "__main__":
    app.run()