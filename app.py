from flask import Flask, render_template

app = Flask(__name__)

# Main page
@app.route("/")
def home():
    return render_template("main.html")

# News section
@app.route("/news")
def news():
    return render_template("news.html")

@app.route("/news/international")
def news_international():
    return render_template("news_international.html")

@app.route("/news/national")
def news_national():
    return render_template("news_national.html")

@app.route("/news/local")
def news_local():
    return render_template("news_local.html")

# Instructions page
@app.route("/instructions")
def instructions():
    return render_template("instructions.html")

# Precautions page
@app.route("/precautions")
def precautions():
    return render_template("precautions.html")

# Common cyber crimes page
@app.route("/cybercrimes")
def cybercrimes():
    return render_template("cybercrimes.html")


if __name__ == "__main__":
    app.run(debug=True)
