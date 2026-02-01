from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import Flag, Solve, Lab
from extensions import db

flags = Blueprint("flags", __name__)

@flags.route("/submit", methods=["GET", "POST"])
@login_required
def submit_flag():
    labs = Lab.query.all()

    if request.method == "POST":
        lab_id = int(request.form["lab_id"])
        submitted_flag = request.form["flag"]

        flag = Flag.query.filter_by(flag_value=submitted_flag, lab_id=lab_id).first()

        if not flag:
            flash("Incorrect flag")
            return redirect(url_for("flags.submit_flag"))

        existing_solve = Solve.query.filter_by(
            user_id=current_user.id, flag_id=flag.id
        ).first()

        if existing_solve:
            flash("You already solved this flag")
            return redirect(url_for("flags.submit_flag"))

        solve = Solve(user_id=current_user.id, lab_id=lab_id, flag_id=flag.id)
        current_user.points += Lab.query.get(lab_id).points

        db.session.add(solve)
        db.session.commit()

        flash("Flag correct! Points awarded 🎉")
        return redirect(url_for("main.home"))

    return render_template("submit_flag.html", labs=labs)