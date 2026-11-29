from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import os

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": os.getenv('FRONTEND_URL', '*')}})
app.config['SECRET_KEY'] = os.getenv('JWT_SECRET', 'dev_secret')

socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/api/health')
def health():
    return jsonify({"status": "ok"})

# Placeholder for more routes (students, recruiters, jobs, etc.)

@socketio.on('connect')
def handle_connect():
    emit('connected', {'msg': 'socket connected'})

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
