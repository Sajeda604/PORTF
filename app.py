import json, os
from flask import Flask, render_template, abort

app = Flask(__name__)
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "projects.json"), encoding="utf-8") as f:
    DATA = json.load(f)
BY_SLUG = {p["slug"]: p for p in DATA["projects"]}


def of_kind(kind):
    return [p for p in DATA["projects"] if p["kind"] == kind]


@app.route("/")
def index():
    return render_template("index.html", me=DATA["profile"],
                           featured=of_kind("original"),
                           learning=of_kind("learning"),
                           library=of_kind("opensource"))


@app.route("/project/<slug>")
def project(slug):
    p = BY_SLUG.get(slug)
    if not p:
        abort(404)
    return render_template("project.html", me=DATA["profile"], p=p)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
