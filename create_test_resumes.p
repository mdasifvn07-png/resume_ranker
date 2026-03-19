# create_test_resumes.py
# Run this ONCE to generate three sample PDF resumes for testing.
# Command: python create_test_resumes.py

import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

os.makedirs("uploads", exist_ok=True)

resumes = {
    "alice_brown.pdf": [
        "Alice Brown",
        "Email: alice@example.com | Phone: 555-0001",
        "",
        "SUMMARY",
        "Data scientist with 5 years of experience in Python, machine learning,",
        "deep learning, and NLP. Strong background in deploying ML models on AWS.",
        "",
        "SKILLS",
        "Python, SQL, Machine Learning, Deep Learning, NLP, TensorFlow, PyTorch,",
        "Pandas, NumPy, Docker, AWS, Git, Linux, Scikit-learn",
        "",
        "EXPERIENCE",
        "Senior Data Scientist - DataCorp (2019 - Present)",
        "  - Led NLP projects for text classification achieving 94% accuracy",
        "  - Deployed models to AWS using Docker containers",
        "  - Mentored a team of 3 junior data scientists",
        "",
        "Data Analyst - Analytics Inc (2017 - 2019)",
        "  - Built dashboards using Python and SQL",
        "",
        "EDUCATION",
        "M.Sc. Data Science - Tech University, 2017",
    ],
    "john_doe.pdf": [
        "John Doe",
        "Email: john@example.com | Phone: 555-0002",
        "",
        "SUMMARY",
        "Software engineer with 4 years of experience in Python and machine",
        "learning. Comfortable working with data pipelines and REST APIs.",
        "",
        "SKILLS",
        "Python, SQL, Machine Learning, Pandas, NumPy, Scikit-learn,",
        "Flask, Git, Linux, REST API",
        "",
        "EXPERIENCE",
        "ML Engineer - TechStartup (2020 - Present)",
        "  - Built customer churn prediction models using Scikit-learn",
        "  - Developed Flask APIs to serve ML models",
        "",
        "Junior Developer - WebAgency (2018 - 2020)",
        "  - Maintained Python backend services",
        "",
        "EDUCATION",
        "B.Tech Computer Science - State University, 2018",
    ],
    "jane_smith.pdf": [
        "Jane Smith",
        "Email: jane@example.com | Phone: 555-0003",
        "",
        "SUMMARY",
        "Frontend developer with 2 years of experience in React and JavaScript.",
        "No machine learning background.",
        "",
        "SKILLS",
        "JavaScript, TypeScript, React, HTML, CSS, Bootstrap, Node.js,",
        "MongoDB, Git",
        "",
        "EXPERIENCE",
        "Frontend Developer - WebCo (2022 - Present)",
        "  - Built responsive UIs using React and Bootstrap",
        "  - Integrated REST APIs into frontend applications",
        "",
        "EDUCATION",
        "B.Sc. Information Technology - City College, 2022",
    ],
}

for filename, lines in resumes.items():
    path = os.path.join("uploads", filename)
    c    = canvas.Canvas(path, pagesize=letter)
    y    = 740
    for line in lines:
        c.setFont("Helvetica-Bold" if line.isupper() and len(line) < 20 else "Helvetica", 11)
        c.drawString(55, y, line)
        y -= 17
        if y < 60:
            c.showPage()
            y = 740
    c.save()
    print(f"Created: {path}")

print("\nAll test resumes created in the uploads/ folder.")