import os
import boto3
from botocore.exceptions import ClientError, NoCredentialsError
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

BUCKET = "sumangala-s3-test-2026-481"
s3 = boto3.client("s3")

PAGE = """
<h2>File Upload to S3</h2>
<form method="post" action="/upload" enctype="multipart/form-data">
  <input type="file" name="file">
  <button type="submit">Upload</button>
</form>
{% if message %}<p>{{ message }}</p>{% endif %}
<h3>Files in S3</h3>
<ul>
{% for name in files %}
  <li>{{ name }}</li>
{% else %}
  <li>No files yet</li>
{% endfor %}
</ul>
"""


def list_files():
    response = s3.list_objects_v2(Bucket=BUCKET, Prefix="uploads/")
    return [obj["Key"] for obj in response.get("Contents", [])]


@app.route("/")
def home():
    try:
        files = list_files()
        message = request.args.get("message", "")
    except (ClientError, NoCredentialsError) as error:
        return "Could not read the bucket: " + str(error), 500
    return render_template_string(PAGE, files=files, message=message)


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if file is None or file.filename == "":
        return "No file selected", 400
    filename = os.path.basename(file.filename)
    try:
        s3.upload_fileobj(file, BUCKET, "uploads/" + filename)
    except (ClientError, NoCredentialsError) as error:
        return "Upload failed: " + str(error), 500
    return redirect("/?message=Uploaded+" + filename)


if __name__ == "__main__":
    app.run(debug=True)