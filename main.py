import helper
from flask import Flask, request, Response, render_template, redirect, url_for

app = Flask(__name__)


@app.route("/")
def index():
    items = helper.get_all()
    return render_template("index.html", items=items)


@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("text")
    deadline = request.form.get("deadline")
    if not deadline:
        deadline = None
    helper.add(text, deadline)
    return redirect(url_for("index"))


@app.route("/update/<int:index>")
def update(index):
    helper.update(index)
    return redirect(url_for("index"))


@app.route("/download")
def download():
    csv_data = helper.get_csv()
    return Response(
        csv_data,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=traktanden.csv"},
    )
