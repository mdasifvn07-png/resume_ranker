# report_generator.py
# Generates downloadable reports.
# generate_csv_report() → CSV string
# generate_pdf_report() → PDF bytes (using ReportLab)

import csv
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_csv_report(candidates_data):
    """
    Build a CSV string from the ranked candidates list.
    Returns a UTF-8 encoded string (not a file — Flask wraps it).
    """
    output = io.StringIO()
    fieldnames = ['Rank', 'Name', 'Score (%)', 'Quality Score', 'Experience (yrs)',
                  'Matched Skills', 'Missing Skills']
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()

    for i, c in enumerate(candidates_data, start=1):
        writer.writerow({
            'Rank':             i,
            'Name':             c.get('name', 'Unknown'),
            'Score (%)':        c.get('score', 0),
            'Quality Score':    c.get('quality_score', 0),
            'Experience (yrs)': c.get('experience', 0),
            'Matched Skills':   ', '.join(c.get('matched_skills', [])),
            'Missing Skills':   ', '.join(c.get('missing_skills', []))
        })

    output.seek(0)
    return output.getvalue()


def generate_pdf_report(candidates_data, job_title="Position"):
    """
    Build a PDF report using ReportLab.
    Returns a BytesIO buffer that Flask can send as a file download.
    """
    buffer = io.BytesIO()
    doc    = SimpleDocTemplate(buffer, pagesize=letter,
                               leftMargin=40, rightMargin=40,
                               topMargin=40, bottomMargin=40)
    styles   = getSampleStyleSheet()
    elements = []

    # ── Title ────────────────────────────────────────────
    elements.append(Paragraph(f"Resume Ranking Report", styles['Title']))
    elements.append(Paragraph(f"Position: {job_title}", styles['Normal']))
    elements.append(Spacer(1, 16))

    # ── Table ────────────────────────────────────────────
    header = ['#', 'Candidate', 'Score', 'Exp.', 'Matched Skills (top 3)']
    rows   = [header]

    for i, c in enumerate(candidates_data, start=1):
        top3_skills = ', '.join(c.get('matched_skills', [])[:3]) or '—'
        rows.append([
            str(i),
            c.get('name', 'Unknown'),
            f"{c.get('score', 0)}%",
            f"{c.get('experience', 0)} yrs",
            top3_skills
        ])

    table = Table(rows, colWidths=[30, 130, 55, 45, 260])
    table.setStyle(TableStyle([
        # Header row
        ('BACKGROUND',    (0, 0), (-1, 0),  colors.HexColor('#4A55A2')),
        ('TEXTCOLOR',     (0, 0), (-1, 0),  colors.white),
        ('FONTNAME',      (0, 0), (-1, 0),  'Helvetica-Bold'),
        ('FONTSIZE',      (0, 0), (-1, 0),  10),
        # Data rows — alternating background
        ('ROWBACKGROUNDS',(0, 1), (-1, -1), [colors.white, colors.HexColor('#F0F2FF')]),
        ('FONTSIZE',      (0, 1), (-1, -1), 9),
        # All cells
        ('GRID',          (0, 0), (-1, -1), 0.4, colors.HexColor('#CCCCCC')),
        ('VALIGN',        (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING',    (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING',   (0, 0), (-1, -1), 6),
    ]))

    elements.append(table)
    doc.build(elements)
    buffer.seek(0)
    return buffer