from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>Welkom op CRM app!</h1>', 200

@app.route('/healthcheck')
def healthcheck():
    return jsonify(status='ok'), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
