from flask import Flask
from flask import request
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/calc')
def handle_calc():
    # param = request.args.get('target','') # 파라미터 뽑는법
    # print(param)
    if target := request.args.get('target'): # 코끼리 연산자 사용법. == 오른쪽이 존재하면 타겟에 넣고, 타겟이 존재하면 실행
        print(target)

    return {"success": True, "message": "Hello World!"}

@app.route('/user/<name>', methods=['GET'])
def user_name(name): # PathValuable 뽑는법
    print(name)
    return {"success": True, "message": "Hello World!"}

@app.route('/message', methods=['POST'])
def handle_message_post():
    print(json.loads(request.data)) # request.data 가 일반적인 body
    return {"success": True, "message": "Hello World!"}

@app.route('/simulate', methods=['POST'])
def handle_simulate_post():
    body = request.get_json() #사실 얘만 있으면 됌. get_json() 하면 알아서 딕셔너리로 받아줌
    print(body)
    print(type(body))
    print(body["count"])
    print(body["objective"])
    return {"success": True, "message": "Hello World!"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True) # 이게 있어야 로컬호스트 말고 일반 경로로도 들어올 수 있음?