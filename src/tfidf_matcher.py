from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_tfidf_score(resume_text: str, jd_text: str) -> float:
    """Return the keyword-overlap percentage between a resume and job description."""
    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])

    # Compare vector 0 (resume) against vector 1 (job description)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(float(similarity) * 100, 2)


if __name__ == "__main__":
    from src.extract_text import extract_text_from_pdf

    sample_jd = """
    Looking for a B.Tech Computer Science intern skilled in Python, SQL, Git,
    data structures, machine learning, and web development.
    """
    resume = extract_text_from_pdf("data/sample_resume.pdf")
    score = calculate_tfidf_score(resume, sample_jd)
    print(f"TF-IDF Keyword Match Score: {score}%")