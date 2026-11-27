import os
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

PAGE = """
<h2>File Upload</h2>
<form method="post" action="/upload" enctype="multipart/form-data">
  <input type="file" name="file">
  <button type="submit">Upload</button>
</form>
<h3>Uploaded files</h3>
<ul>
{% for name in files %}
  <li>{{ name }}</li>
{% else %}
  <li>No files yet</li>
{% endfor %}
</ul>
"""


@app.route("/")
def home():
    files = sorted(os.listdir(UPLOAD_FOLDER))
    return render_template_string(PAGE, files=files)


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if file is None or file.filename == "":
        return "No file selected", 400
    filename = os.path.basename(file.filename)
    file.save(os.path.join(UPLOAD_FOLDER, filename))
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)