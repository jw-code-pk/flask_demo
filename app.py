from flask import Flask, request, render_template
from markupsafe import escape

app = Flask(__name__)


@app.route("/")
def index():
    return "<p>Let's get started!</p>"


@app.route("/hello")
def hello():
    name = request.args.get("name")
    return f"<p>Hello, {escape(name)}!</p>"


@app.route("/show/<string:username>")
def show(username: str):
    return f"<p>User: {escape(username)}</p>"


@app.get("/login")
def get_login():
    return (render_template("login.html"), 200)


@app.post("/create")
def create():
    username = request.form["username"]
    password = request.form["password"]

    return (f"<p>User created: {escape(username)}, {password}", 203)
