import os

from flask import Flask
from flask_demo.api import auth, game
from flask_demo import extensions


def create_app(test_config=None):
    app = Flask(__name__)
    app.register_blueprint(auth.bp)
    app.register_blueprint(game.bp)

    app.config["MONGO_URI"] = "mongodb://localhost:27017/test_db"

    extensions.mongo.init_app(app)
    extensions.socketio.init_app(app)

    os.makedirs(app.instance_path, exist_ok=True)

    with app.app_context():
        import flask_demo.api.sockets.game

    return app
