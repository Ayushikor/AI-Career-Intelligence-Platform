# Convert proficiency levels into numerical scores

PROFICIENCY_SCORES = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

def calculate_proficiency_score(skill_proficiency):

    if not skill_proficiency:
        return 0

    total_score = 0

    for skill, proficiency in skill_proficiency.items():

        total_score += PROFICIENCY_SCORES.get(
            proficiency, 0
        )

    maximum_score = len(skill_proficiency) * 3

    proficiency_percentage = (
        total_score / maximum_score
    ) * 100

    return round(proficiency_percentage, 2)

def calculate_skill_match_score(match_percentage):

    # Keep the score between 0 and 100
    match_percentage = max(0, min(match_percentage, 100))

    return round(match_percentage, 2)

def calculate_job_readiness(
    match_percentage,
    skill_proficiency
):

    # Calculate skill match score
    match_score = calculate_skill_match_score(
        match_percentage
    )

    # Calculate proficiency score
    proficiency_score = calculate_proficiency_score(
        skill_proficiency
    )

    # Assign weights
    match_weight = 0.6
    proficiency_weight = 0.4

    # Calculate final readiness score
    readiness_score = (
        match_score * match_weight
        + proficiency_score * proficiency_weight
    )

    return round(readiness_score, 2)

if __name__ == "__main__":

    # Sample candidate proficiency
    skill_proficiency = {
        "Python": "Advanced",
        "SQL": "Intermediate",
        "Pandas": "Intermediate",
        "NumPy": "Beginner"
    }

    # Sample skill match percentage
    match_percentage = 75

    # Calculate proficiency score
    proficiency_score = calculate_proficiency_score(
        skill_proficiency
    )

    # Calculate skill match score
    match_score = calculate_skill_match_score(
        match_percentage
    )

    # Calculate final readiness score
    readiness_score = calculate_job_readiness(
        match_percentage,
        skill_proficiency
    )

    print("\nJob Readiness Analysis")

    print("\nSkill Match Score:")
    print(match_score, "%")

    print("\nProficiency Score:")
    print(proficiency_score, "%")

    print("\nFinal Job Readiness Score:")
    print(readiness_score, "/ 100")