# ranking_model.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def compute_similarity_scores(jd_processed, resumes_dict):
    if not resumes_dict:
        return {}
    filenames  = list(resumes_dict.keys())
    all_texts  = [jd_processed] + [resumes_dict[f] for f in filenames]
    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=1,
        sublinear_tf=True
    )
    tfidf_matrix   = vectorizer.fit_transform(all_texts)
    jd_vector      = tfidf_matrix[0]
    resume_vectors = tfidf_matrix[1:]
    scores = {}
    for i, filename in enumerate(filenames):
        raw = cosine_similarity(jd_vector, resume_vectors[i])[0][0]
        scores[filename] = round(raw * 100, 2)
    return scores
def calculate_quality_score(similarity_score, matched_skills,
                             total_required, experience_years, has_education):
    skill_ratio      = (len(matched_skills) / max(total_required, 1)) * 100
    experience_score = min(experience_years * 10, 100)
    education_score  = 100 if has_education else 0
    return round(
        similarity_score  * 0.50 +
        skill_ratio       * 0.30 +
        experience_score  * 0.10 +
        education_score   * 0.10, 2
    )
def detect_duplicates(resumes_dict, threshold=0.90):
    if len(resumes_dict) < 2:
        return []
    filenames  = list(resumes_dict.keys())
    texts      = list(resumes_dict.values())
    vectorizer = TfidfVectorizer(max_features=3000)
    matrix     = vectorizer.fit_transform(texts)
    duplicates = []
    for i in range(len(filenames)):
        for j in range(i + 1, len(filenames)):
            sim = cosine_similarity(matrix[i], matrix[j])[0][0]
            if sim >= threshold:
                duplicates.append(
                    (filenames[i], filenames[j], round(sim * 100, 2))
                )
    return duplicates