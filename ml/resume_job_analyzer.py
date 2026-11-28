from pathlib import Path

from ml.pdf_extractor import extract_text_from_pdf
from ml.skill_extractor import extract_skills
from ml.job_description_analyzer import analyze_job_description
from ml.skill_gap_analyzer import analyze_skill_gap


def analyze_resume_against_job(pdf_path, job_description):

    # Step 1: Extract text from resume PDF
    resume_text = extract_text_from_pdf(pdf_path)

    if not resume_text.strip():
        print("Could not extract text from resume.")
        return None

    # Step 2: Extract resume skills
    resume_skills = extract_skills(resume_text)

    # Step 3: Extract required job skills
    required_skills = analyze_job_description(job_description)

    # Step 4: Analyze skill gaps
    result = analyze_skill_gap(
        resume_skills,
        required_skills
    )

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        **result
    }


if __name__ == "__main__":

    pdf_path = Path(
        "datasets/Alex Johnson - Data Analyst Resume.pdf"
    )

    job_description = """
    We are looking for a Data Analyst with strong Python
    and SQL skills.

    Candidates should have experience with Pandas, NumPy,
    Excel, Power BI, Statistics, and Data Visualization.

    Knowledge of Machine Learning and Tableau is a plus.
    """

    report = analyze_resume_against_job(
        pdf_path,
        job_description
    )

    if report:

        print("\n========== RESUME SKILLS ==========")

        for skill in report["resume_skills"]:
            print("-", skill)

        print("\n========== REQUIRED JOB SKILLS ==========")

        for skill in report["required_skills"]:
            print("-", skill)

        print("\n========== MATCHED SKILLS ==========")

        for skill in report["matched_skills"]:
            print("-", skill)

        print("\n========== MISSING SKILLS ==========")

        for skill in report["missing_skills"]:
            print("-", skill)

        print("\n========== EXTRA SKILLS ==========")

        for skill in report["extra_skills"]:
            print("-", skill)

        print("\n========== FINAL MATCH SCORE ==========")

        print(report["match_percentage"], "%")