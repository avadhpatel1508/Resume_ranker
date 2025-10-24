import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from utils.extract_text import extract_text
from utils.scoring import compute_score
from config import resumes_collection, UPLOAD_FOLDER, SECRET_KEY

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.secret_key = SECRET_KEY

# ensure uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_resume():
    file = request.files.get("resume")
    job_desc = request.form.get("job_desc")

    if not file or not job_desc:
        flash("Please upload a file and enter a job description.")
        return redirect(url_for("index"))

    filename = secure_filename(file.filename)
    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(path)

    try:
        resume_text = extract_text(path)
        score = compute_score(resume_text, job_desc)

        # Save to MongoDB
        resumes_collection.insert_one({
            "filename": filename,
            "job_description": job_desc,
            "score": score
        })

        return render_template("result.html", filename=filename, score=score)

    except Exception as e:
        flash(str(e))
        return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
