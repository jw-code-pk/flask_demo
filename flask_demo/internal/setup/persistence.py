from flask_demo.extensions import mongo


def _init_constraints():
    mongo.db.users.create_index([("username", 1)], unique=True)


def init():
    _init_constraints()
