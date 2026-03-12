from flask import Flask, request, jsonify, send_file
import os
import uuid
from PyPDF2 import PdfReader

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
EXTRACTED_FOLDER = "extracted"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXTRACTED_FOLDER, exist_ok=True)


# ----------- Helper Function -----------

def extract_text_from_pdf(pdf_path, txt_path):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)


# ----------- API 1: Upload PDF -----------

@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files allowed"}), 400

    job_id = str(uuid.uuid4())

    pdf_path = os.path.join(UPLOAD_FOLDER, f"{job_id}.pdf")
    txt_path = os.path.join(EXTRACTED_FOLDER, f"{job_id}.txt")

    file.save(pdf_path)

    extract_text_from_pdf(pdf_path, txt_path)

    return jsonify({"job_id": job_id}), 200


# ----------- API 2: Retrieve Extracted Text -----------

@app.route("/text/<job_id>", methods=["GET"])
def get_text(job_id):

    txt_path = os.path.join(EXTRACTED_FOLDER, f"{job_id}.txt")

    if not os.path.exists(txt_path):
        return jsonify({"error": "job not found"}), 404

    return send_file(txt_path, as_attachment=True)


# ----------- Run Server -----------

if __name__ == "__main__":
    app.run(port=5000)