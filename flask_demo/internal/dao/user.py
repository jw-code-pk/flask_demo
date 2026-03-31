from flask_demo.extensions import mongo


def create_user(username: str, password: str):
    new_user = {"username": username, "password": password}
    result = mongo.db.users.insert_one(new_user)
    print(result.inserted_id)
