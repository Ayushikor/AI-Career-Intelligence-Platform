from ml.pdf_extractor import extract_text_from_pdf
from ml.skill_extractor import extract_skills
from ml.job_description_analyzer import analyze_job_description
from ml.skill_gap_analyzer import analyze_skill_gap
from ml.proficiency_predictor import train_model, predict_proficiency
from ml.job_readiness_scorer import calculate_job_readiness
from ml.skill_recommender import recommend_skills
from ml.learning_path_generator import generate_learning_path
from ml.learning_progress_tracker import (
    track_learning_progress,
    mark_topic_completed,
    calculate_overall_progress,
    generate_progress_summary
)


def analyze_candidate(pdf_path, job_description):

    resume_text = extract_text_from_pdf(pdf_path)

    if not resume_text.strip():
        print("Could not extract text from resume.")
        return None

    resume_skills = extract_skills(resume_text)

    # Train the proficiency model once
    model, feature_columns = train_model()

    # Predict proficiency for each candidate skill
    skill_proficiency = {}

    for skill in resume_skills:
        skill_proficiency[skill] = predict_proficiency(
            skill=skill,
            experience_years=2,
            projects=4,
            assessment_score=75,
            model=model,
            feature_columns=feature_columns
        )

    # Analyze job description
    required_skills = analyze_job_description(job_description)

    # Analyze skill gaps
    gap_result = analyze_skill_gap(
        resume_skills,
        required_skills
    )

    # Calculate overall job readiness score
    readiness_score = calculate_job_readiness(
        match_percentage=gap_result["match_percentage"],
        skill_proficiency=skill_proficiency
    )

    # Generate skill recommendations
    recommendations = recommend_skills(
        gap_result["missing_skills"]
    )

    # Extract recommended skill names
    recommended_skills = [
        item["skill"] for item in recommendations
    ]

    # Generate personalized learning paths
    learning_plan = generate_learning_path(
        recommended_skills
    )

    # Initialize completed topics
    completed_topics = {
    "Excel": ["Excel Basics"]
}

    # Track progress for each skill
    progress_report = track_learning_progress(
        learning_plan,
        completed_topics
    )

    # Calculate overall learning progress
    overall_progress = calculate_overall_progress(
        learning_plan,
        completed_topics
    )

    # Generate progress summary
    progress_summary = generate_progress_summary(
        progress_report
    )

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "skill_proficiency": skill_proficiency,
        "readiness_score": readiness_score,
        "recommendations": recommendations,
        "learning_plan": learning_plan,
        "progress_report": progress_report,
        "overall_progress": overall_progress,
        "progress_summary": progress_summary,
        **gap_result
    }


if __name__ == "__main__":

    pdf_path = "datasets/Alex Johnson - Data Analyst Resume.pdf"

    job_description = """
    We are looking for a Data Analyst with strong Python
    and SQL skills.

    Candidates should have experience with Pandas, NumPy,
    Excel, Power BI, Statistics, and Data Visualization.

    Knowledge of Machine Learning and Tableau is a plus.
    """

    result = analyze_candidate(pdf_path, job_description)

    if result:

        print("\n===== Candidate Analysis Results =====")

        print("\nResume Skills:")
        print(result["resume_skills"])

        print("\nRequired Skills:")
        print(result["required_skills"])

        print("\nSkill Proficiency:")
        print(result["skill_proficiency"])

        print("\nMatched Skills:")
        print(result["matched_skills"])

        print("\nMissing Skills:")
        print(result["missing_skills"])

        print("\nExtra Skills:")
        print(result["extra_skills"])

        print("\nMatch Percentage:")
        print(result["match_percentage"], "%")

        print("\nJob Readiness Score:")
        print(result["readiness_score"], "/ 100")

        print("\n===== Skill Recommendations =====")

        for item in result["recommendations"]:
            print(
                item["skill"],
                "->",
                item["priority"]
            )

        print("\n===== Personalized Learning Plans =====")

        for skill, topics in result["learning_plan"].items():

            print("\nLearning Path for", skill)

            for step_number, topic in enumerate(topics, start=1):
                print(step_number, ".", topic)

        print("\n===== Learning Progress by Skill =====")

        for skill, data in result["progress_report"].items():

            print("\nSkill:", skill)
            print("Progress:", data["progress_percentage"], "%")
            print("Completed:", data["completed_topics"])
            print("Total Topics:", data["total_topics"])
            print("Remaining:", data["remaining_topics"])

        print("\n===== Overall Learning Progress =====")

        overall = result["overall_progress"]

        print("Completed Topics:", overall["completed_topics"])
        print("Total Topics:", overall["total_topics"])
        print("Overall Progress:", overall["overall_progress"], "%")

        print("\n===== Learning Status Summary =====")

        for skill, data in result["progress_summary"].items():

            print(
                skill,
                "->",
                data["status"],
                "(",
                data["progress"],
                "%)"
            )