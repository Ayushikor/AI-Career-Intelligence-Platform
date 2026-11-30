def calculate_progress(completed_topics, total_topics):
    if total_topics == 0:
        return 0

    progress_percentage = (completed_topics / total_topics) * 100

    return round(progress_percentage, 2)

def track_learning_progress(learning_plan, completed_topics):
    progress_report = {}

    for skill, topics in learning_plan.items():
        total_topics = len(topics)

        completed = completed_topics.get(skill, [])

        completed_count = len(completed)

        percentage = calculate_progress(
            completed_count,
            total_topics
        )

        progress_report[skill] = {
            "completed_topics": completed_count,
            "total_topics": total_topics,
            "progress_percentage": percentage,
            "remaining_topics": [
                topic for topic in topics
                if topic not in completed
            ]
        }

    return progress_report

def mark_topic_completed(skill, topic, learning_plan, completed_topics):

    if skill not in learning_plan:
        print("Skill not found!")
        return completed_topics

    if topic not in learning_plan[skill]:
        print("Topic not found in learning plan!")
        return completed_topics

    if skill not in completed_topics:
        completed_topics[skill] = []

    if topic not in completed_topics[skill]:
        completed_topics[skill].append(topic)
        print(f"Completed: {topic}")
    else:
        print(f"Already completed: {topic}")

    return completed_topics

def calculate_overall_progress(learning_plan, completed_topics):

    total_topics = 0
    total_completed = 0

    for skill, topics in learning_plan.items():

        total_topics += len(topics)

        completed = completed_topics.get(skill, [])

        total_completed += len(completed)

    overall_percentage = calculate_progress(
        total_completed,
        total_topics
    )

    return {
        "completed_topics": total_completed,
        "total_topics": total_topics,
        "overall_progress": overall_percentage
    }

def generate_progress_summary(progress_report):

    summary = {}

    for skill, data in progress_report.items():

        percentage = data["progress_percentage"]

        if percentage == 100:
            status = "Completed"

        elif percentage > 0:
            status = "In Progress"

        else:
            status = "Not Started"

        summary[skill] = {
            "status": status,
            "progress": percentage
        }

    return summary

if __name__ == "__main__":

    learning_plan = {
        "Excel": [
            "Excel Basics",
            "Formulas",
            "Pivot Tables",
            "Charts"
        ],
        "Power BI": [
            "Introduction",
            "Power Query",
            "Data Modeling",
            "DAX"
        ]
    }

    completed_topics = {
        "Excel": [
            "Excel Basics",
            "Formulas"
        ],
        "Power BI": [
            "Introduction"
        ]
    }

    mark_topic_completed(
        "Excel",
        "Pivot Tables",
        learning_plan,
        completed_topics
    )

    report = track_learning_progress(
        learning_plan,
        completed_topics
    )

    for skill, data in report.items():

        print("\nSkill:", skill)
        print("Completed:", data["completed_topics"])
        print("Total Topics:", data["total_topics"])
        print("Progress:", data["progress_percentage"], "%")
        print("Remaining Topics:", data["remaining_topics"])

        overall = calculate_overall_progress(
        learning_plan,
        completed_topics
    )

    print("\n===== Overall Learning Progress =====")
    print("Completed Topics:", overall["completed_topics"])
    print("Total Topics:", overall["total_topics"])
    print("Overall Progress:", overall["overall_progress"], "%")

    summary = generate_progress_summary(report)

    print("\n===== Learning Status Summary =====")

    for skill, data in summary.items():

        print(f"{skill}: {data['status']} ({data['progress']}%)")