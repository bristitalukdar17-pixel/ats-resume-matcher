import re
from pypdf import PdfReader


def extract_text_from_pdf(pdf_file) -> str:
    """Read all pages of a PDF and return cleaned plain text."""
    reader = PdfReader(pdf_file)
    pages_text = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages_text.append(text)

    raw_text = " ".join(pages_text)
    # Replace multiple spaces, tabs, and newlines with a single space
    clean_text = re.sub(r"\s+", " ", raw_text).strip()
    return clean_text


if __name__ == "__main__":
    sample_path = "data/sample_resume.pdf"
    extracted = extract_text_from_pdf(sample_path)
    print(f"Total characters extracted: {len(extracted)}\n")
    print(extracted[:500])