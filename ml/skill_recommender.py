# Define priority levels for different skills

SKILL_PRIORITIES = {
    "Python": "High",
    "SQL": "High",
    "Excel": "High",
    "Statistics": "High",
    "Power BI": "High",
    "Data Analysis": "High",
    "Machine Learning": "Medium",
    "Data Visualization": "Medium",
    "Tableau": "Medium",
    "Pandas": "Medium",
    "NumPy": "Medium",
    "Deep Learning": "Low",
    "Computer Vision": "Low"
}


def recommend_skills(missing_skills):

    recommendations = []

    for skill in missing_skills:

        priority = SKILL_PRIORITIES.get(
            skill,
            "Medium"
        )

        recommendations.append({
            "skill": skill,
            "priority": priority
        })

    # Sort recommendations by priority
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    recommendations.sort(
        key=lambda item: priority_order[item["priority"]]
    )

    return recommendations

if __name__ == "__main__":

    missing_skills = [
        "Tableau",
        "Excel",
        "Data Visualization",
        "Power BI",
        "Statistics"
    ]

    recommendations = recommend_skills(missing_skills)

    print("\nSkill Recommendations:")

    for item in recommendations:
        print(
            item["skill"],
            "->",
            item["priority"]
        )