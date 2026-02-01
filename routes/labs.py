from flask import Blueprint, render_template, send_from_directory
from models import Lab
import os

labs = Blueprint("labs", __name__)

LAB_FOLDER = "labs"

@labs.route("/labs")
def labs_list():
    all_labs = Lab.query.all()
    return render_template("labs.html", labs=all_labs)


@labs.route("/labs/<slug>")
def lab_detail(slug):
    lab = Lab.query.filter_by(slug=slug).first_or_404()
    return render_template("lab_detail.html", lab=lab)


@labs.route("/download/<filename>")
def download_lab(filename):
    return send_from_directory(LAB_FOLDER, filename, as_attachment=True)