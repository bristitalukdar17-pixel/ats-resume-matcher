import streamlit as st

from src.extract_text import extract_text_from_pdf
from src.semantic_matcher import calculate_semantic_score
from src.skill_extractor import analyze_skill_gap
from src.tfidf_matcher import calculate_tfidf_score

st.set_page_config(page_title="ATS Resume Matcher", layout="wide")

st.title("ATS Resume & Job Description Matcher")
st.write(
    "Upload a PDF resume and paste a job description to see keyword overlap, "
    "AI semantic similarity, and missing technical skills."
)

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

with col2:
    jd_text = st.text_area(
        "Paste Job Description",
        height=200,
        placeholder="Paste the full job description here...",
    )

if st.button("Analyze Match", type="primary"):
    if not uploaded_file or not jd_text.strip():
        st.warning("Please upload a PDF resume and paste a job description first.")
    else:
        with st.spinner("Analyzing resume..."):
            resume_text = extract_text_from_pdf(uploaded_file)

            if not resume_text:
                st.error(
                    "Could not extract text from this PDF. "
                    "It may be a scanned image instead of a text-based PDF."
                )
            else:
                tfidf_score = calculate_tfidf_score(resume_text, jd_text)
                semantic_score = calculate_semantic_score(resume_text, jd_text)
                skill_result = analyze_skill_gap(resume_text, jd_text)
                skill_score = skill_result["skill_score"]

                # Combine all three signals into one final weighted score
                has_jd_skills = bool(
                    skill_result["matched_skills"] or skill_result["missing_skills"]
                )
                if has_jd_skills:
                    final_score = round(
                        0.50 * semantic_score
                        + 0.35 * skill_score
                        + 0.15 * tfidf_score,
                        2,
                    )
                else:
                    final_score = round(
                        0.75 * semantic_score + 0.25 * tfidf_score, 2
                    )

                st.divider()
                st.subheader(f"Overall Match Score: {final_score}%")
                st.progress(min(100, max(0, int(final_score))))

                m1, m2, m3 = st.columns(3)
                m1.metric("AI Semantic Match", f"{semantic_score}%")
                m2.metric("Skill Match", f"{skill_score}%")
                m3.metric("TF-IDF Keyword Match", f"{tfidf_score}%")

                st.divider()
                s1, s2 = st.columns(2)

                with s1:
                    st.subheader("Matched Skills")
                    if skill_result["matched_skills"]:
                        for skill in skill_result["matched_skills"]:
                            st.success(skill)
                    else:
                        st.info("No exact skill matches found from the skill list.")

                with s2:
                    st.subheader("Missing Skills")
                    if skill_result["missing_skills"]:
                        for skill in skill_result["missing_skills"]:
                            st.error(skill)
                    else:
                        st.success("No missing skills detected from the job description.")

                with st.expander("View Extracted Resume Text"):
                    st.write(resume_text)