import pdfplumber
from pathlib import Path

from ml.skill_extractor import extract_skills


def extract_text_from_pdf(pdf_path):
    extracted_text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        return extracted_text

    except Exception as error:
        print("Error reading PDF:", error)
        return ""


def analyze_resume(pdf_path):
    resume_text = extract_text_from_pdf(pdf_path)

    print("Extracted Resume Text:")
    print(resume_text)

    if not resume_text.strip():
        print("No text found in the PDF.")
        return []

    skills = extract_skills(resume_text)

    return skills


if __name__ == "__main__":
    pdf_path = Path("datasets/Alex Johnson - Data Analyst Resume.pdf")

    print("PDF Path:", pdf_path.resolve())
    print("File exists:", pdf_path.exists())

    skills = analyze_resume(pdf_path)

    print("\nExtracted Skills:")

    for skill in skills:
        print("-", skill)