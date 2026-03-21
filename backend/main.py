"""
AdaptAI — Flask Backend (no FastAPI/uvicorn dependency)
Endpoints:
  POST /api/analyze
  POST /api/upload/resume
  POST /api/upload/jd
  GET  /api/catalog
  GET  /api/catalog/summary
  GET  /api/health
"""

import json
import logging
import sys
import os

from flask import Flask, request, jsonify

from adaptive_engine import AdaptiveEngine, pathway_to_dict
from course_catalog import get_all_modules, get_catalog_summary
from skill_extractor import extract_resume_skills, extract_jd_skills, extract_text_from_pdf

logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = AdaptiveEngine()


# ── Manual CORS (no flask-cors needed) ───────────────
@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response

@app.route("/api/<path:path>", methods=["OPTIONS"])
def handle_options(path):
    return jsonify({}), 200


# ── Endpoints ─────────────────────────────────────────

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "AdaptAI v1.0"})


@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    resume_text = (data.get("resume_text") or "").strip()
    jd_text     = (data.get("jd_text")     or "").strip()
    hire_name   = (data.get("hire_name")   or "New Hire").strip()
    target_role = (data.get("target_role") or "Target Role").strip()

    if not resume_text:
        return jsonify({"error": "resume_text is required"}), 400
    if not jd_text:
        return jsonify({"error": "jd_text is required"}), 400

    logger.info("Analyzing '%s' → '%s'", hire_name, target_role)

    resume_skills, resume_note = extract_resume_skills(resume_text)
    jd_skills,    jd_note     = extract_jd_skills(jd_text)

    if not resume_skills:
        return jsonify({"error": "Could not extract skills from resume. Please provide richer text."}), 422
    if not jd_skills:
        return jsonify({"error": "Could not extract skills from JD. Please provide richer text."}), 422

    pathway = engine.generate(
        resume_skills=resume_skills,
        jd_skills=jd_skills,
        hire_name=hire_name,
        target_role=target_role,
    )

    return jsonify({
        "status": "success",
        "pathway": pathway_to_dict(pathway),
        "resume_extraction_note": resume_note,
        "jd_extraction_note": jd_note,
    })


@app.post("/api/upload/resume")
def upload_resume():
    return _handle_upload()

@app.post("/api/upload/jd")
def upload_jd():
    return _handle_upload()

def _handle_upload():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    f = request.files["file"]
    content = f.read()
    if f.filename.lower().endswith(".pdf"):
        text = extract_text_from_pdf(content)
        if not text:
            return jsonify({"error": "Could not extract text from PDF"}), 422
    else:
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError:
            text = content.decode("latin-1")
    return jsonify({"filename": f.filename, "text": text, "char_count": len(text)})


@app.get("/api/catalog")
def get_catalog():
    modules = get_all_modules()
    return jsonify({"modules": modules, "total": len(modules)})

@app.get("/api/catalog/summary")
def catalog_summary():
    return jsonify(get_catalog_summary())


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    logger.info("Starting AdaptAI on port %d", port)
    app.run(host="0.0.0.0", port=port, debug=False)
