# experience_detector.py
import re
import datetime
EXPERIENCE_PATTERNS = [
    r'(\d+)\+?\s*years?\s+of\s+experience',
    r'(\d+)\+?\s*years?\s+experience',
    r'experience\s+of\s+(\d+)\+?\s*years?',
    r'over\s+(\d+)\s*years?',
    r'more\s+than\s+(\d+)\s*years?',
    r'(\d+)\s*-\s*(\d+)\s*years?\s+of\s+experience',
]
def detect_explicit_experience(text):
    text_lower = text.lower()
    years_found = []
    for pattern in EXPERIENCE_PATTERNS:
        matches = re.findall(pattern, text_lower)
        for match in matches:
            if isinstance(match, tuple):
                years_found.append(max(int(x) for x in match if x.isdigit()))
            else:
                years_found.append(int(match))
    return max(years_found) if years_found else 0
def detect_from_date_ranges(text):
    pattern = r'(20\d{2}|19\d{2})\s*[-to]+\s*(20\d{2}|present|current)'
    matches = re.findall(pattern, text.lower())
    current_year = datetime.datetime.now().year
    total = 0
    for start, end in matches:
        s = int(start)
        e = current_year if end in ('present', 'current') else int(end)
        total += max(0, e - s)
    return min(total, 30)
def get_experience_years(text):
    explicit = detect_explicit_experience(text)
    if explicit > 0:
        return explicit
    return detect_from_date_ranges(text)