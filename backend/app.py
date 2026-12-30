from flask import Flask, render_template

app = Flask(__name__)

posts = [
    {
        "title": "Post 1",
         "body": "What am building and learning."
    },
    {
        "title": "Post 2",
         "body": "What i learnt from building and fixing."
    },
]
@app.route("/")
def home():
    return render_template("index.html", posts=posts)

@app.route("/about")
def about():
    return "about me."
