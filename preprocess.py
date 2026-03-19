# preprocess.py
import spacy
import re
print("[SpaCy] Loading English model...")
nlp = spacy.load("en_core_web_sm")
print("[SpaCy] Model loaded.")
def clean_text(text):
    text = re.sub(r'http\S+|www\S+', ' ', text)
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'\+?\d[\d\s\-().]{7,}\d', ' ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
def preprocess_text(text):
    text = clean_text(text.lower())
    doc = nlp(text)
    tokens = [
        token.lemma_
        for token in doc
        if not token.is_stop
        and not token.is_punct
        and not token.is_space
        and len(token.lemma_) > 2
    ]
    return " ".join(tokens)
def extract_noun_phrases(text):
    doc = nlp(text[:10000])
    return [chunk.text.lower() for chunk in doc.noun_chunks]