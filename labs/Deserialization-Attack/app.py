from flask import Flask, request, render_template, redirect
import base64
import json

app = Flask(__name__)

FLAG = "flag{deserialization_privilege_escalation}"

def encode_data(data):
    return base64.b64encode(json.dumps(data).encode()).decode()

def decode_data(data):
    return json.loads(base64.b64decode(data).decode())

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form["username"]
        role = "user"

        data = {"username": username, "role": role}
        cookie = encode_data(data)

        resp = redirect("/dashboard")
        resp.set_cookie("session_data", cookie)
        return resp

    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    cookie = request.cookies.get("session_data")

    if not cookie:
        return redirect("/")

    try:
        data = decode_data(cookie)
    except:
        return "Invalid session"

    if data.get("role") == "admin":
        flag = FLAG
    else:
        flag = "You are a normal user."

    return render_template("dashboard.html", user=data["username"], role=data["role"], flag=flag)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)