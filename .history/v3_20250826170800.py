# import uuid
# random_uuid=uuid.uuid4()
# print(random_uuid)
from flask import Flask,request,jsonify
user_dict={}
app=Flask(__name__)
@app.route("/index",methods=["GET"])
def get_user_dict():
    with open('db.txt', 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()  # 去掉行末的换行符和多余空格
            token,name=line.split(',')
            # print(token)
            # print(name)
            user_dict[token]=name
        # print(user_dict)
    return user_dict
def bili():
    """
    授权用户：用户用get请求携带参数访问/index,且必须携带自身唯一标识符token
    服务端拿到token后，去db.txt中查询该token是否存在
    如果存在,则允许使用我们的功能
    """
    token=request.args.get("token")
    #token 是否为空
    if not token:
        return jsonify({"code":401,"msg":"请携带token访问"})
    #token 是否合法
    if token in user_dict:
        return jsonify({"code":200,"msg":"success","status":True})
    
if __name__ == "__main__":
    # get_user_dict()
    app.run()