from flask import Flask,jsonify,request
app=Flask(__name__)
#要求：客户只能用Post 请求发送数据，服务端拿到参数后，返回json数据
@app.route("/index",methods=["POST"])
def get_data():
    # 以json格式打印获取的参数
    # print(request.json())
    # print(request.json.get(参数名))
    return jsonify({"status":True,"data":'aaaaa'})