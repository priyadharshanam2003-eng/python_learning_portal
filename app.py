import secrets
import uuid
from pathlib import Path

from flask import Flask, Response, abort, render_template, session, url_for

from db import query
from lessons import LESSONS

app = Flask(__name__)

key_file = Path(__file__).with_name("secret.key")
if not key_file.exists():
    key_file.write_text(secrets.token_hex(32))
app.secret_key = key_file.read_text()


def user_id():
    session.permanent = True
    if "user" not in session:
        session["user"] = uuid.uuid4().hex
    return session["user"]


@app.context_processor
def menu():
    rows = query("SELECT slug FROM progress WHERE user = ?", (user_id(),))
    return {"menu": LESSONS, "finished": [r[0] for r in rows]}


@app.route("/progress/<slug>", methods=["POST"])
def save_progress(slug):
    if slug not in [x["slug"] for x in LESSONS]:
        abort(404)
    query("INSERT OR IGNORE INTO progress VALUES (?, ?)", (user_id(), slug))
    return "", 204


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/lesson/<slug>")
def lesson(slug):
    for i, item in enumerate(LESSONS):
        if item["slug"] == slug:
            nxt = LESSONS[i + 1] if i + 1 < len(LESSONS) else None
            return render_template("lesson.html", lesson=item, nxt=nxt)
    abort(404)


@app.route("/robots.txt")
def robots():
    text = f"User-agent: *\nAllow: /\nSitemap: {url_for('sitemap', _external=True)}\n"
    return Response(text, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    urls = [url_for("home", _external=True)]
    urls += [url_for("lesson", slug=x["slug"], _external=True) for x in LESSONS]
    body = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>'
    return Response(xml, mimetype="application/xml")


if __name__ == "__main__":
    app.run(debug=True)
