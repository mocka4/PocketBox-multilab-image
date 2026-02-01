from flask import Flask, request, render_template_string
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
FLAG = "POCKET{upload_bypass_pro}"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML = """
<h2>Upload an Image</h2>
<form method="POST" enctype="multipart/form-data">
    <input type="file" name="file">
    <button type="submit">Upload</button>
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def upload():
    message = ""
    if request.method == "POST":
        file = request.files["file"]

        if file.filename.endswith(".png") or file.filename.endswith(".jpg"):
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            message = "File uploaded successfully!"

            if file.filename.endswith(".php.png"):
                message += f" Flag: {FLAG}"
        else:
            message = "Only images allowed!"

    return render_template_string(HTML, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)