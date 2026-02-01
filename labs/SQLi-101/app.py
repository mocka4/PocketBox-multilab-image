from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

FLAG = "POCKET{login_bypass_success}"

HTML = """
<h2>Login</h2>
<form method="POST">
    Username: <input name="username"><br>
    Password: <input name="password" type="password"><br>
    <button type="submit">Login</button>
</form>
<p>{{ message }}</p>
"""

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    c.execute("DELETE FROM users")
    c.execute("INSERT INTO users VALUES ('admin', 'supersecret')")
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()

        # ❌ VULNERABLE QUERY
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        result = c.execute(query).fetchone()
        conn.close()

        if result:
            message = f"Login successful! Flag: {FLAG}"
        else:
            message = "Invalid credentials"

    return render_template_string(HTML, message=message)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001)
