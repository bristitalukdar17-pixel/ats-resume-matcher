import re

SKILLS_DB = [
    "python", "java", "c", "c++", "c#", "javascript", "typescript", "html", "css",
    "sql", "mysql", "postgresql", "mongodb", "git", "github", "linux",
    "docker", "aws", "react", "node.js", "flask", "django", "fastapi",
    "machine learning", "deep learning", "nlp", "data structures",
    "algorithms", "pandas", "numpy", "scikit-learn", "tensorflow",
    "pytorch", "streamlit", "excel", "power bi", "tableau", "web development",
    "rest api", "oop", "dbms", "operating systems", "computer networks",
]


def extract_skills(text: str) -> set[str]:
    """Return a set of known technical skills found in the text."""
    text_lower = text.lower()
    found = set()

    for skill in SKILLS_DB:
        # Match whole skills without confusing 'C' with 'C++' or 'Java' with 'JavaScript'
        pattern = r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])"
        if re.search(pattern, text_lower):
            found.add(skill)

    return found


def analyze_skill_gap(resume_text: str, jd_text: str) -> dict:
    """Compare skills required by the JD against skills found in the resume."""
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)

    skill_score = round((len(matched) / len(jd_skills)) * 100, 2) if jd_skills else 0.0

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "skill_score": skill_score,
    }


if __name__ == "__main__":
    from src.extract_text import extract_text_from_pdf

    sample_jd = """
    Looking for a B.Tech Computer Science intern skilled in Python, SQL, Git,
    data structures, machine learning, and web development.
    """
    resume = extract_text_from_pdf("data/sample_resume.pdf")
    result = analyze_skill_gap(resume, sample_jd)

    print(f"Skill Match Score: {result['skill_score']}%")
    print(f"Matched Skills:    {result['matched_skills']}")
    print(f"Missing Skills:    {result['missing_skills']}")