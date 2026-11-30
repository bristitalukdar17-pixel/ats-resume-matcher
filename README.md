# ATS Resume & Job Description Matcher

An NLP web application that compares a PDF resume against a job description and outputs an overall match score along with matched and missing technical skills.

## How It Works
- **AI Semantic Similarity (50%):** Uses the pre-trained `all-MiniLM-L6-v2` Sentence-Transformer model with cosine similarity to compare contextual meaning.
- **Skill Overlap (35%):** Uses boundary-aware regex matching to extract technical skills without false positives (e.g., `Java` vs. `JavaScript`, `C` vs. `C++`).
- **TF-IDF Keyword Overlap (15%):** Uses `scikit-learn` TF-IDF (unigrams + bigrams) with cosine similarity as a keyword baseline.

## Tech Stack
Python, `sentence-transformers`, `scikit-learn`, `pypdf`, Regex, Streamlit

## Run Locally
```bash
git clone https://github.com/bristitalukdar17-pixel/ats-resume-matcher.git
cd ats-resume-matcher
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Live Demo
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ats-resume-matcher-bristi.streamlit.app)