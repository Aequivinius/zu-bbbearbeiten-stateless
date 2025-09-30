# main.py (relevante Ausschnitte)
from flask import Flask, render_template, request, redirect, url_for
import helper

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    todos = helper.get_all()
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add():
    title = (request.form.get("title") or "").strip()
    date_str = (request.form.get("date") or "").strip()
    if title and date_str:
        helper.add(title, date_str)
    return redirect(url_for("index"))

@app.route("/download")
def get_csv():
    return Response(
        helper.get_csv(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=zu-bbbearbeiten.csv"},
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0")
