from flask import Flask, request

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def echo(path):
    return f'Hello from {request.url}'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)