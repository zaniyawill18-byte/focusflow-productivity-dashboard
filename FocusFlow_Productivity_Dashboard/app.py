"""A small Flask app for practicing focus and task planning."""

from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
def home():
    # Flask opens the main dashboard template when someone visits the home page.
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
