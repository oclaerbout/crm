from flask import Flask, jsonify

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        return '<h1>Welkom op CRM app!</h1>', 200

    @app.route('/healthcheck')
    def healthcheck():
        return jsonify(status='ok'), 200

    return app
