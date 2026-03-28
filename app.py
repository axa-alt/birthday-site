from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/wish")
def wish():
    return render_template("wish.html")

@app.route("/poem")
def poem():
    return render_template("poem.html")

@app.route("/heart")
def heart():
    return render_template("heart.html")

if __name__ == "__main__":
    app.run(debug=True)
    