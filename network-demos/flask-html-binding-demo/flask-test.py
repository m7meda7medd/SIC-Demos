from flask import Flask, request, render_template
app = Flask(__name__)

@app.route("/method_post", methods=["GET", "POST"])
def method_post():
    if request.method == "POST":
        id_ = request.form["id"]
        pw  = request.form["password"]
        return f"POST: id={id_}, password={pw}"
    return render_template("page.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
