from flask import Blueprint, render_template

bp = Blueprint("game", __name__, url_prefix="/game")


@bp.route("/")
def index():
    return render_template("game.html")
