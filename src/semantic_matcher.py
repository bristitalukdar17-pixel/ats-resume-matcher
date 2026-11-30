from sentence_transformers import SentenceTransformer, util

MODEL_NAME = "all-MiniLM-L6-v2"
_model = None


def get_model() -> SentenceTransformer:
    """Load the Transformer model once and reuse it across calls."""
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def calculate_semantic_score(resume_text: str, jd_text: str) -> float:
    """Return the meaning-based similarity percentage between a resume and JD."""
    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    model = get_model()
    embeddings = model.encode([resume_text, jd_text], convert_to_tensor=True)

    # Cosine similarity between resume embedding (0) and JD embedding (1)
    similarity = util.cos_sim(embeddings[0], embeddings[1]).item()

    # Prevent tiny negative values on completely unrelated texts
    similarity = max(0.0, similarity)
    return round(similarity * 100, 2)


if __name__ == "__main__":
    from src.extract_text import extract_text_from_pdf
    from src.tfidf_matcher import calculate_tfidf_score

    sample_jd = """
    Looking for a B.Tech Computer Science intern skilled in Python, SQL, Git,
    data structures, machine learning, and web development.
    """
    resume = extract_text_from_pdf("data/sample_resume.pdf")

    tfidf_score = calculate_tfidf_score(resume, sample_jd)
    semantic_score = calculate_semantic_score(resume, sample_jd)

    print(f"TF-IDF Keyword Score:  {tfidf_score}%")
    print(f"AI Semantic Score:     {semantic_score}%")