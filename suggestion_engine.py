
# suggestion_engine.py
SUGGESTIONS_DB = {
    "python": {
        "courses": [
            "Python for Everybody - Coursera (free to audit)",
            "Automate the Boring Stuff - automatetheboringstuff.com"
        ],
        "practice": [
            "Build a CLI tool that reads and writes files",
            "Scrape a website using requests and BeautifulSoup"
        ],
        "resources": ["docs.python.org", "realpython.com"]
    },
    "machine learning": {
        "courses": [
            "Machine Learning Specialization - Andrew Ng Coursera",
            "Fast.ai Practical Deep Learning - free at fast.ai"
        ],
        "practice": [
            "Build a house price predictor on Kaggle",
            "Complete the Titanic survival challenge on Kaggle"
        ],
        "resources": ["scikit-learn.org/stable/tutorial", "kaggle.com/learn"]
    },
    "deep learning": {
        "courses": [
            "Deep Learning Specialization - deeplearning.ai Coursera",
            "PyTorch official 60-minute blitz tutorial"
        ],
        "practice": [
            "Build an image classifier using CNN",
            "Train a text classification model with PyTorch"
        ],
        "resources": ["pytorch.org/tutorials", "tensorflow.org/tutorials"]
    },
    "sql": {
        "courses": [
            "SQL for Data Science - Coursera",
            "SQLZoo interactive tutorials - free at sqlzoo.net"
        ],
        "practice": [
            "Solve 20 LeetCode SQL problems",
            "Build a personal expense tracker using SQLite"
        ],
        "resources": ["sqlzoo.net", "pgexercises.com"]
    },
    "nlp": {
        "courses": [
            "NLP Specialization - Coursera",
            "Hugging Face NLP course - huggingface.co/course"
        ],
        "practice": [
            "Build a sentiment analyzer using SpaCy",
            "Fine-tune BERT on a text classification dataset"
        ],
        "resources": ["spacy.io/usage", "huggingface.co/course"]
    },
    "tensorflow": {
        "courses": [
            "TensorFlow Developer Certificate - Coursera",
            "TensorFlow official tutorials at tensorflow.org"
        ],
        "practice": [
            "Build a handwritten digit classifier using MNIST",
            "Train a time-series forecasting model"
        ],
        "resources": ["tensorflow.org/tutorials", "keras.io/examples"]
    },
    "pytorch": {
        "courses": [
            "PyTorch for Deep Learning - Udemy",
            "Official PyTorch tutorials at pytorch.org/tutorials"
        ],
        "practice": [
            "Implement a neural network from scratch",
            "Build an image classification app"
        ],
        "resources": ["pytorch.org/tutorials", "paperswithcode.com"]
    },
    "aws": {
        "courses": [
            "AWS Cloud Practitioner Essentials - AWS Training free",
            "A Cloud Guru AWS courses"
        ],
        "practice": [
            "Deploy a Flask app to AWS Elastic Beanstalk",
            "Set up an S3 static website"
        ],
        "resources": ["aws.amazon.com/training", "acloudguru.com"]
    },
    "docker": {
        "courses": [
            "Docker and Kubernetes - Udemy Stephen Grider",
            "Play with Docker labs - labs.play-with-docker.com"
        ],
        "practice": [
            "Dockerize your Flask application",
            "Build multi-container app using Docker Compose"
        ],
        "resources": ["docs.docker.com/get-started"]
    },
    "react": {
        "courses": [
            "React - The Complete Guide - Udemy",
            "Scrimba React course - free at scrimba.com"
        ],
        "practice": [
            "Build a todo app with React hooks",
            "Clone a simple social media feed"
        ],
        "resources": ["react.dev", "scrimba.com/learn/learnreact"]
    },
}

DEFAULT_SUGGESTION = {
    "courses":   ["Search this topic on Coursera, Udemy, or edX"],
    "practice":  ["Build a small project using this technology"],
    "resources": ["Read the official documentation first"]
}


def get_suggestions(missing_skills):
    result = {}
    for skill in missing_skills:
        key = skill.lower().strip()
        result[skill] = SUGGESTIONS_DB.get(key, DEFAULT_SUGGESTION)
    return result


def generate_summary(name, experience, matched_skills, missing_skills):
    skills_str  = ", ".join(matched_skills[:3]) if matched_skills else "no matched skills"
    missing_str = ", ".join(missing_skills[:2]) if missing_skills else "none"
    exp_str     = f"{experience} years of experience" if experience > 0 else "unspecified experience"
    return (
        f"{name} is a candidate with {exp_str}, "
        f"demonstrating skills in {skills_str}. "
        f"{'Missing: ' + missing_str + '.' if missing_skills else 'All required skills matched.'}"
    )
