from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "weak-secret-key"  # 🔥 Weak and guessable

users = {
    "admin": "supersecret",
    "user": "password"
}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            session["username"] = username
            return redirect("/dashboard")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/")

    if session["username"] == "admin":
        flag = "flag{session_hijacked}"
    else:
        flag = "Only admins can see the flag."

    return render_template("dashboard.html", user=session["username"], flag=flag)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)