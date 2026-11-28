def analyze_skill_gap(resume_skills, required_skills):

    # Convert lists into sets
    resume_set = set(resume_skills)
    required_set = set(required_skills)

    # Find matched skills
    matched_skills = resume_set & required_set

    # Find missing skills
    missing_skills = required_set - resume_set

    # Find extra skills
    extra_skills = resume_set - required_set

    # Calculate skill match percentage
    if len(required_set) > 0:
        match_percentage = (
            len(matched_skills) / len(required_set)
        ) * 100
    else:
        match_percentage = 0

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "extra_skills": sorted(extra_skills),
        "match_percentage": round(match_percentage, 2)
    }


if __name__ == "__main__":

    resume_skills = [
        "Python",
        "SQL",
        "Pandas",
        "NumPy"
    ]

    required_skills = [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Excel",
        "Power BI",
        "Tableau",
        "Statistics"
    ]

    result = analyze_skill_gap(
        resume_skills,
        required_skills
    )

    print("\nMatched Skills:")
    for skill in result["matched_skills"]:
        print("-", skill)

    print("\nMissing Skills:")
    for skill in result["missing_skills"]:
        print("-", skill)

    print("\nExtra Skills:")
    for skill in result["extra_skills"]:
        print("-", skill)

    print("\nSkill Match Percentage:")
    print(result["match_percentage"], "%")