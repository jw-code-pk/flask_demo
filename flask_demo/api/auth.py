from flask import Blueprint, request, render_template
from flask_demo.internal.wu import auth as auth_wu

bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.get("/login")
def get_login():
    return (render_template("login.html"), 200)


@bp.get("/signup")
def get_signup():
    return (render_template("signup.html"), 200)


@bp.post("/authenticate")
def post_authenticate():
    username = request.form["username"]
    password = request.form["password"]

    if auth_wu.authenticate_user(username, password):
        return ({"status": "ok"}, 200)
    else:
        return ({"status": "error"}, 401)


@bp.post("/create")
def create_user():
    username = request.form["username"]
    password = request.form["password"]

    auth_wu.create_user(username, password)

    return ({"status": "ok"}, 201)
