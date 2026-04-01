from typing import Optional

from flask_demo.extensions import mongo


def find_by_username(username: str) -> Optional[dict]:
    result = mongo.db.users.find_one({"username": username})
    return result


def create(username: str, password: str):
    new_user = {"username": username, "password": password}
    result = mongo.db.users.insert_one(new_user)
    print(result.inserted_id)
