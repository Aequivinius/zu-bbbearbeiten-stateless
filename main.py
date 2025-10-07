import helper
from flask import Flask, request, Response, render_template, redirect, url_for
app = Flask(__name__)

@app.route("/")  ##definierung URL
def index():
    #Hier werden die Daten an die inddex.html übergeben 
    items = helper.get_all()
    return render_template('index.html', items=items)


@app.route('/add', methods=["POST"]) ##definierung URL
def add():
    text = request.form.get("text")
    helper.add(text)
    return redirect(url_for("index"))


@app.route('/update/<int:index>')  ##definierung URL
def update(index):
    helper.update(index)
    return redirect(url_for("index"))