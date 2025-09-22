from flask import Flask, request

with open("/var/run/secrets/kubernetes.io/serviceaccount/namespace") as f:
    namespace = f.read().strip()

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def echo(path):
    return f'Request to {request.url} lands in namespace {namespace}'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)