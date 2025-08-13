#基于flask框架的web应用
#pip install flask
from flask import Flask, render_template, request

app = Flask(__name__)

data = [
    {"id": 1, "name": "中秋节","num": 0},
    {"id": 2, "name": "春节", "num": 0},
    {"id": 3, "name": "建军节", "num": 0},
    {"id": 4, "name": "国庆节", "num": 0},
    {"id": 5, "name": "教师节", "num": 0}
]

@app.route('/index')
def index():
    return render_template('index.html',data =data)  
@app.route('/dianzan')
def dianzan():
    id = request.args.get('id')
    print(f"想要给{id}点赞！！")

    data[int(id)-1]['num'] += 1
    return render_template('index.html', data=data)

if __name__ == "__main__":
    app.run(debug=True)