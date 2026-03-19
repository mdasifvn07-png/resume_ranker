# skill_extractor.py
# Scans text for known technical skills using regex word-boundary matching.
# Extend SKILLS_DB to add more skills at any time.

import re

SKILLS_DB = {
    "programming_languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "ruby",
        "go", "rust", "swift", "kotlin", "scala", "r", "matlab", "php",
        "perl", "bash", "shell", "sql", "nosql"
    ],
    "data_science": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "data analysis", "data science", "statistics",
        "tensorflow", "pytorch", "keras", "scikit-learn", "pandas", "numpy",
        "matplotlib", "seaborn", "jupyter", "spark", "hadoop"
    ],
    "web_development": [
        "react", "angular", "vue", "node.js", "django", "flask", "fastapi",
        "express", "spring", "laravel", "html", "css", "bootstrap", "tailwind",
        "rest api", "graphql", "microservices"
    ],
    "databases": [
        "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
        "sqlite", "oracle", "cassandra", "dynamodb", "firebase"
    ],
    "cloud_devops": [
        "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "gitlab",
        "github actions", "terraform", "ansible", "linux", "git", "ci/cd"
    ],
    "soft_skills": [
        "leadership", "communication", "teamwork", "problem solving",
        "project management", "agile", "scrum", "kanban"
    ]
}

# Flatten all skills into one list for fast scanning
ALL_SKILLS = [skill for skills in SKILLS_DB.values() for skill in skills]


def extract_skills(text):
    """
    Find all known skills present in the given text.
    Uses \\b word boundaries so 'r' won't match inside 'react'.
    Returns a sorted list of unique matched skills.
    """
    text_lower = text.lower()
    found = set()
    for skill in ALL_SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found.add(skill)
    return sorted(list(found))


def find_matched_skills(required_skills, candidate_skills):
    """Skills in both required AND candidate lists."""
    req = set(s.lower() for s in required_skills)
    cand = set(s.lower() for s in candidate_skills)
    return sorted(list(req & cand))


def find_missing_skills(required_skills, candidate_skills):
    """Skills in required list but NOT in candidate list."""
    req = set(s.lower() for s in required_skills)
    cand = set(s.lower() for s in candidate_skills)
    return sorted(list(req - cand))