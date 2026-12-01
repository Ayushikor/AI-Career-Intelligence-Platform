SKILL_QUESTIONS = {
    "Python": (
        "Explain the difference between a list, tuple, and dictionary "
        "in Python. When would you use each one?"
    ),
    "SQL": (
        "Write a SQL query that returns the top five customers "
        "by total order value."
    ),
    "Excel": (
        "How would you use a PivotTable to summarize monthly sales data?"
    ),
    "Power BI": (
        "Explain how you would build a Power BI dashboard "
        "for a sales team."
    ),
    "Data Visualization": (
        "How do you choose the right chart type "
        "for comparing categories over time?"
    ),
    "Machine Learning": (
        "What is the difference between supervised "
        "and unsupervised machine learning?"
    )
}


def generate_interview_questions(skills):
    questions = []
    used_skills = set()

    for skill in skills:
        if skill in used_skills:
            continue

        used_skills.add(skill)

        question = SKILL_QUESTIONS.get(
            skill,
            "How would you apply " + skill +
            " in a real-world data project?"
        )

        questions.append({
            "skill": skill,
            "question": question
        })

    if not questions:
        questions.append({
            "skill": "General",
            "question": (
                "Tell me about a project where you solved "
                "a challenging problem using data."
            )
        })

    return questions