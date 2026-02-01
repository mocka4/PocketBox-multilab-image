from flask import Blueprint, render_template
from models import User

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")


@main.route("/scoreboard")
def scoreboard():
    top_users = User.query.order_by(User.points.desc()).limit(10).all()
    return render_template("scoreboard.html", users=top_users)