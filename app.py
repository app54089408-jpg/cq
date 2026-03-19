from flask import Flask, jsonify
from config import Config
from utils import format_response

app = Flask(__name__)
app.config.from_object(Config)


@app.route('/')
def index():
    return format_response({'message': 'Welcome to Flask App'})


@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})


@app.route('/api/health')
def api_health():
    return format_response({'status': 'healthy', 'service': 'api'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
