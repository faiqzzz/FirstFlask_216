from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    name = request.form.get("name", "")
    message = request.form.get("message", "")
    return f"Halo {name}, pesanmu: {message}"

if __name__ == "__main__":
    app.run(debug=True)
