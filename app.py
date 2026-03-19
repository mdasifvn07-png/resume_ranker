# app.py
# Flask web application.
# Defines all URL routes and orchestrates the full analysis pipeline.

import os
import io
from flask import (Flask, render_template, request, redirect,
                   url_for, flash, send_file)
from werkzeug.utils import secure_filename

from resume_parser      import extract_resume_text
from preprocess         import preprocess_text
from skill_extractor    import extract_skills, find_matched_skills, find_missing_skills
from experience_detector import get_experience_years
from ranking_model      import (compute_similarity_scores,
                                 calculate_quality_score,
                                 detect_duplicates)
from suggestion_engine  import get_suggestions, generate_summary
from report_generator   import generate_csv_report, generate_pdf_report

# ── App setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = "resumeRanker_secret_2024"   # required for flash messages

UPLOAD_FOLDER    = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}
app.config["UPLOAD_FOLDER"]      = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024   # 16 MB limit

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# In-memory storage for analysis results
# (fine for a single-user local tool; use a database for multi-user)
analysis_results = {}


# ── Helper functions ─────────────────────────────────────────────────────────
def allowed_file(filename):
    """Return True if the file has a .pdf extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def filename_to_name(filename):
    """Convert 'john_doe_resume.pdf' to 'John Doe'."""
    name = filename.replace('.pdf', '').replace('_', ' ').replace('-', ' ')
    return name.title()


# ── Routes ───────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    """Home page."""
    return render_template('index.html')


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Upload page. On POST, runs the full analysis pipeline."""
    if request.method == 'POST':

        # 1. Get job description text and title from the form
        job_description = request.form.get('job_description', '').strip()
        job_title       = request.form.get('job_title', 'Position').strip()

        if not job_description:
            flash('Please paste a job description.', 'error')
            return redirect(url_for('upload'))

        # 2. Get uploaded resume files from the form
        uploaded_files = request.files.getlist('resumes')
        if not uploaded_files or all(f.filename == '' for f in uploaded_files):
            flash('Please upload at least one PDF resume.', 'error')
            return redirect(url_for('upload'))

        # 3. Save valid PDFs to the uploads folder
        saved_files = []
        for file in uploaded_files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                saved_files.append((filename, filepath))

        if not saved_files:
            flash('No valid PDF files found. Please upload .pdf files only.', 'error')
            return redirect(url_for('upload'))

        # ── Analysis pipeline ────────────────────────────────────────────────

        # 4. Preprocess job description
        jd_processed = preprocess_text(job_description)
        jd_skills    = extract_skills(job_description)

        # 5. Extract and preprocess each resume
        resumes_processed = {}
        resumes_raw       = {}
        for filename, filepath in saved_files:
            raw_text             = extract_resume_text(filepath)
            resumes_raw[filename]       = raw_text
            resumes_processed[filename] = preprocess_text(raw_text)

        # 6. Compute TF-IDF cosine similarity scores
        scores = compute_similarity_scores(jd_processed, resumes_processed)

        # 7. Build full candidate profile for each resume
        candidates = []
        for filename, score in scores.items():
            raw          = resumes_raw[filename]
            cand_skills  = extract_skills(raw)
            matched      = find_matched_skills(jd_skills, cand_skills)
            missing      = find_missing_skills(jd_skills, cand_skills)
            experience   = get_experience_years(raw)
            has_edu      = any(kw in raw.lower() for kw in [
                'bachelor', 'master', 'phd', 'degree',
                'university', 'college', 'b.tech', 'b.sc', 'mba'
            ])
            quality      = calculate_quality_score(
                score, matched, len(jd_skills), experience, has_edu
            )
            name         = filename_to_name(filename)
            summary      = generate_summary(name, experience, matched, missing)
            suggestions  = get_suggestions(missing)

            candidates.append({
                'filename':      filename,
                'name':          name,
                'score':         score,
                'quality_score': quality,
                'matched_skills':matched,
                'missing_skills':missing,
                'all_skills':    cand_skills,
                'experience':    experience,
                'has_education': has_edu,
                'summary':       summary,
                'suggestions':   suggestions
            })

        # 8. Sort by score (highest first) and add rank numbers
        candidates.sort(key=lambda x: x['score'], reverse=True)
        for i, c in enumerate(candidates):
            c['rank'] = i + 1

        # 9. Detect duplicate resumes
        duplicates = detect_duplicates(resumes_processed)

        # 10. Store results in memory for other routes to access
        analysis_results['candidates']      = candidates
        analysis_results['job_description'] = job_description
        analysis_results['job_title']       = job_title
        analysis_results['jd_skills']       = jd_skills
        analysis_results['duplicates']      = duplicates

        return redirect(url_for('results'))

    # GET request — just show the upload form
    return render_template('upload.html')


@app.route('/results')
def results():
    """Results page — ranked candidate table."""
    if not analysis_results.get('candidates'):
        flash('No results yet. Please upload resumes first.', 'warning')
        return redirect(url_for('upload'))

    return render_template('results.html',
        candidates  = analysis_results['candidates'],
        job_title   = analysis_results.get('job_title', ''),
        jd_skills   = analysis_results.get('jd_skills', []),
        duplicates  = analysis_results.get('duplicates', [])
    )


@app.route('/candidate/<filename>')
def candidate_profile(filename):
    """Individual candidate detail page."""
    candidates = analysis_results.get('candidates', [])
    candidate  = next((c for c in candidates if c['filename'] == filename), None)

    if not candidate:
        flash('Candidate not found.', 'error')
        return redirect(url_for('results'))

    return render_template('candidate_profile.html',
        candidate = candidate,
        jd_skills = analysis_results.get('jd_skills', [])
    )


@app.route('/analytics')
def analytics():
    """Analytics dashboard with Chart.js charts."""
    candidates = analysis_results.get('candidates', [])
    if not candidates:
        return redirect(url_for('upload'))

    names  = [c['name']  for c in candidates]
    scores = [c['score'] for c in candidates]

    # Count how often each skill appears across all candidates
    skill_freq = {}
    for c in candidates:
        for skill in c['all_skills']:
            skill_freq[skill] = skill_freq.get(skill, 0) + 1

    top_skills = sorted(skill_freq.items(), key=lambda x: x[1], reverse=True)[:10]

    return render_template('analytics.html',
        candidates  = candidates,
        names       = names,
        scores      = scores,
        top_skills  = top_skills
    )


@app.route('/download/csv')
def download_csv():
    """Download ranking report as CSV file."""
    candidates = analysis_results.get('candidates', [])
    csv_data   = generate_csv_report(candidates)
    buffer     = io.BytesIO(csv_data.encode('utf-8'))
    buffer.seek(0)
    return send_file(buffer, mimetype='text/csv',
                     as_attachment=True, download_name='ranking_report.csv')


@app.route('/download/pdf')
def download_pdf():
    """Download ranking report as PDF file."""
    candidates = analysis_results.get('candidates', [])
    job_title  = analysis_results.get('job_title', 'Position')
    pdf_buffer = generate_pdf_report(candidates, job_title)
    return send_file(pdf_buffer, mimetype='application/pdf',
                     as_attachment=True, download_name='ranking_report.pdf')


# ── Entry point ──────────────────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True, port=5000)