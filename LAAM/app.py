from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'boukhadra_secret'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/news')
def news():
    return render_template('news.html')

@app.route('/entertainment')
def entertainment():
    return render_template('entertainment.html')

@app.route('/chess')
def chess():
    return render_template('chess.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

# --- CHESS LOBBY ---
active_chess_users = {}

@socketio.on('join_chess_lobby', namespace='/chess')
def on_join_chess_lobby(data):
    username = data.get('username', 'مجهول')
    active_chess_users[request.sid] = username
    emit('lobby_update', list(active_chess_users.values()), broadcast=True)

@socketio.on('disconnect', namespace='/chess')
def on_chess_disconnect():
    if request.sid in active_chess_users:
        del active_chess_users[request.sid]
        emit('lobby_update', list(active_chess_users.values()), broadcast=True)

# --- CHAT & QUEUE ---
chat_users = {}
mic_queue = []

@socketio.on('join_chat', namespace='/chat')
def on_join_chat(data):
    username = data.get('username', 'مجهول')
    chat_users[request.sid] = username
    emit('chat_message', {'user': 'النظام', 'msg': f'{username} انضم إلى الغرفة', 'sys': True}, broadcast=True)
    emit('queue_update', [chat_users.get(sid, 'مجهول') for sid in mic_queue])

@socketio.on('send_message', namespace='/chat')
def on_send_message(data):
    username = chat_users.get(request.sid, 'مجهول')
    emit('chat_message', {'user': username, 'msg': data['msg']}, broadcast=True)

@socketio.on('request_mic', namespace='/chat')
def on_request_mic():
    if request.sid not in mic_queue:
        mic_queue.append(request.sid)
        queue_names = [chat_users.get(sid, 'مجهول') for sid in mic_queue]
        emit('queue_update', queue_names, broadcast=True)
        if len(mic_queue) == 1:
            emit('mic_granted', room=request.sid)

@socketio.on('release_mic', namespace='/chat')
def on_release_mic():
    if request.sid in mic_queue:
        mic_queue.remove(request.sid)
        queue_names = [chat_users.get(sid, 'مجهول') for sid in mic_queue]
        emit('queue_update', queue_names, broadcast=True)
        if mic_queue:
            emit('mic_granted', room=mic_queue[0])

@socketio.on('disconnect', namespace='/chat')
def on_chat_disconnect():
    if request.sid in chat_users:
        username = chat_users[request.sid]
        del chat_users[request.sid]
        emit('chat_message', {'user': 'النظام', 'msg': f'{username} غادر الغرفة', 'sys': True}, broadcast=True)
        if request.sid in mic_queue:
            mic_queue.remove(request.sid)
            queue_names = [chat_users.get(sid, 'مجهول') for sid in mic_queue]
            emit('queue_update', queue_names, broadcast=True)
            if mic_queue and mic_queue[0] != request.sid:
                emit('mic_granted', room=mic_queue[0])

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
