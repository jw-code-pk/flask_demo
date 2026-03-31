from flask import Blueprint, request, render_template
from markupsafe import escape
from flask_demo.internal.dao import user as user_dao

bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.get("/login")
def get_login():
    return (render_template("login.html"), 200)


@bp.post("/create")
def create_user():
    username = request.form["username"]
    password = request.form["password"]

    user_dao.create_user(username, password)

    return (f"<p>User created: {escape(username)}, {password}", 203)
