from flask_demo.extensions import socketio
from flask_socketio import emit

game_state = {"clicks": 0}


@socketio.on("connect")
def handle_connected():
    print("A player joined!")


@socketio.on("player_click")
def handle_click():
    game_state["clicks"] += 1
    # 'broadcast=True' sends the update to EVERY connected player
    emit("update_count", game_state, broadcast=True)
