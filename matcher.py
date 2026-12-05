
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "java", "c++", "sql", "html", "css",
    "javascript", "react", "node.js", "machine learning",
    "deep learning", "artificial intelligence",
    "generative ai", "nlp", "tensorflow", "pytorch",
    "scikit-learn", "pandas", "numpy", "streamlit",
    "flask", "django", "data analysis", "data visualization",
    "power bi", "tableau", "excel", "git", "github",
    "docker", "aws", "azure", "mongodb", "mysql",
    "postgresql", "rest api", "fastapi", "llm",
    "langchain", "rag"
]


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return set(found_skills)


def analyze_resume(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched = resume_skills.intersection(job_skills)
    missing = job_skills - resume_skills

    if job_skills:
        skill_score = (len(matched) / len(job_skills)) * 100
    else:
        skill_score = 0

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0] * 100

    return (
        round(skill_score, 2),
        round(similarity, 2),
        matched,
        missing
    )
