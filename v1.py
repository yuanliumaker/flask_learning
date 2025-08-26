from flask import Flask,request,jsonify
app=Flask(__name__)

@app.route("/hello")
def hello():
    print("hello")
    return f"hello"
#获取参数
#当为GET请求时，参数在url中传递，此时获取参数使用request.args.get("参数名")
#当为POST请求时，参数在请求体中传递，此时获取参数使用request.form.get("参数名")
#当为POST请求且参数为json格式时，参数在请求体中传递，此时获取参数使用request.json.get("参数名")
    return jsonify({"code":200,"msg":"success","data":{"name":"zhangsan","age":18}})


if __name__ == "__main__":
    app.run()