from flask import Flask
from flask import render_template
from flask import request

from crew import ContentCrew

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():

    category = request.form.get("category")
    platform = request.form.get("platform")

    crew = ContentCrew()

    result = crew.run(
        category=category,
        platform=platform
    )

    return render_template(
        "result.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)