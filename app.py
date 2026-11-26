from flask import Flask, render_template, url_for, request, jsonify, flash

app = Flask(__name__, static_folder="assets")

@app.route("/")
def hello_world():
    name = request.args.get("name", default="anonymous")
    subject = request.args.get("subject")
    return render_template("index.html", name=name, sub=subject)

@app.route("/welcome")
def welcome():
    data = {
            "message" : "welcome"
        }
    return jsonify(data), 200

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
            name = request.form["username"]
            password = request.form["password"]

            friends = ["Adam", "bob", "charlie", "zack"]
            header = "<header> anonymous website </header>"
    
            return render_template("welcome.html", name=name, password=password, friends=friends, header=header)
    else:
      return render_template("login.html")

if __name__ == "__main__":
   app.run(debug=True)
