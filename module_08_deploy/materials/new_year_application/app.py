import os

from flask import Flask, render_template, send_from_directory

root_dir = os.path.dirname(os.path.abspath(__file__))

template_folder = os.path.join(root_dir, "templates")
static_directory = os.path.join(template_folder, "static")

app = Flask(__name__, template_folder=template_folder, static_folder=static_directory)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/send_static/<path:path>")
def send_static(path):
    return send_from_directory(static_directory, path)


if __name__ == "__main__":
    app.run(debug=True)
