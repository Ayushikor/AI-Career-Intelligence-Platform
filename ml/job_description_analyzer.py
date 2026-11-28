from ml.skill_extractor import extract_skills


def analyze_job_description(job_description):

    if not job_description.strip():
        print("Job description is empty.")
        return []

    required_skills = extract_skills(job_description)

    return required_skills


if __name__ == "__main__":

    job_description = """
    We are looking for a Data Analyst with strong Python
    and SQL skills.

    Candidates should have experience with Pandas, NumPy,
    Excel, Power BI, Statistics, and Data Visualization.

    Knowledge of Machine Learning and Tableau is a plus.
    """

    skills = analyze_job_description(job_description)

    print("Job Description:")
    print(job_description)

    print("\nRequired Skills:")

    for skill in skills:
        print("-", skill)