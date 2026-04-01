import bcrypt

from flask_demo.internal.dao import user as user_dao


def authenticate_user(username: str, password: str) -> bool:
    user = user_dao.find_by_username(username)

    if user:
        return bcrypt.checkpw(password, user.password)
    else:
        return False


def create_user(username: str, password: str):
    password_hash = bcrypt.hashpwd(password, bcrypt.gensalt())
    user_dao.create(username, password_hash)
