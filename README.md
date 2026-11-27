# Flask S3 File Uploader

This is a small web app I built after my S3 file organizer project. I wanted to see how a file uploaded through a web page could end up in an Amazon S3 bucket, so I used Flask for the web part and Boto3 to talk to AWS.

You open the page, choose a file, click Upload, and the file is stored in S3 under an `uploads/` folder. The same page shows the list of files already in the bucket.

## What it does

- Shows a simple upload form
- Sends the chosen file to S3 with Boto3
- Lists the files stored under `uploads/`
- Shows a clear message if no file is selected, the bucket name is wrong, or the AWS credentials are missing

## What I used

Python, Flask, Boto3, AWS S3, IAM and the AWS CLI.

## How to run it

1. Install the libraries:
   ```
   python -m pip install flask boto3
   ```
2. Connect to AWS with an IAM user that has S3 access:
   ```
   aws configure
   ```
3. Create an S3 bucket and put its name in `app_s3.py`:
   ```python
   BUCKET = "sumangala-s3-test-2026-481"
   ```
4. Start the app:
   ```
   python app_s3.py
   ```
5. Open http://127.0.0.1:5000 in your browser and upload a small test file.

`app.py` is the first version I made, which saves files in a local `uploads` folder instead of S3. I kept it because I built that one first.

## How it works

- The `/` route shows the page and reads the bucket to list the files.
- The `/upload` route receives the file and sends it to S3 with `upload_fileobj`, so the file is not saved on my laptop first.
- My AWS keys stay in `aws configure`. They are never in the code or on GitHub.

## What I learned

- How Flask routes handle a page and a file upload
- How Boto3 uploads and lists objects in S3
- Why keys should never be written in the code
- To read the error message properly. In my last project, a wrong bucket name gave me an Access Denied error, so this time I made the app show the error on the page.



