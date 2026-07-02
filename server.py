import os
from flask import Flask
from flask_socketio import SocketIO, emit
import time

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

timer_state = {
    "startTime": time.time() * 1000,
    "isRunning": True
}
connected_devices = 0

@socketio.on('connect')
def handle_connect():
    global connected_devices
    connected_devices += 1
    print(f"Device Connected. Total: {connected_devices}")
    emit('timerUpdate', timer_state)
    emit('deviceCount', connected_devices, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    global connected_devices
    connected_devices = max(0, connected_devices - 1)
    print(f"Device Disconnected. Total: {connected_devices}")
    emit('deviceCount', connected_devices, broadcast=True)

@socketio.on('restartTimer')
def handle_restart():
    global timer_state
    timer_state["startTime"] = time.time() * 1000
    print("Global Timer Reset Requested!")
    emit('timerUpdate', timer_state, broadcast=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port)