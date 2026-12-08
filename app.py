
from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/success/<name>")
def success(name):
    return "Welcome %s" % name


@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("nm")

    if not user:
        return "Name is required", 400

    return redirect(url_for("success", name=user))


if __name__ == "__main__":
    app.run(debug=True)
