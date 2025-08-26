from flask import Flask,request,jsonify
import redis
import uuid
app=Flask(__name__)
@app.route("/task")
def task():
    """
    下面的功能执行起来比较耗时，因此，当用户发来请求，我们需要生成一个任务id,
    并将任务放到队列，等待worker去执行，然后，用户可以用任务id去轮询任务的执行状态
    worker等待redis队列，一旦接到任务，就执行并将结果返回到结果队列
    调用者等待n秒后携带任务id再次发起请求获取结果
    """

