from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

FLAG = "POCKET{command_injection_master}"

HTML = """
<h2>Ping a Host</h2>
<form method="POST">
    IP Address: <input name="ip"><br>
    <button type="submit">Ping</button>
</form>
<pre>{{ output }}</pre>
"""

@app.route("/", methods=["GET", "POST"])
def ping():
    output = ""
    if request.method == "POST":
        ip = request.form["ip"]

        # ❌ VULNERABLE TO COMMAND INJECTION
        command = f"ping -c 1 {ip}"
        output = os.popen(command).read()

        if "FLAG" in ip:
            output += f"\nFlag: {FLAG}"

    return render_template_string(HTML, output=output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)