# Define learning paths for different skills

LEARNING_PATHS = {

    "Power BI": [
        "Introduction to Power BI",
        "Data Cleaning with Power Query",
        "Data Modeling",
        "DAX Fundamentals",
        "Dashboard Development",
        "Build a Sales Analytics Dashboard"
    ],

    "Excel": [
        "Excel Basics",
        "Formulas and Functions",
        "Sorting and Filtering",
        "Pivot Tables",
        "Data Visualization",
        "Build an Excel Sales Report"
    ],

    "Statistics": [
        "Descriptive Statistics",
        "Mean, Median and Mode",
        "Probability Fundamentals",
        "Hypothesis Testing",
        "Correlation and Regression",
        "Analyze a Real-World Dataset"
    ],

    "Tableau": [
        "Introduction to Tableau",
        "Connecting to Data Sources",
        "Data Preparation",
        "Charts and Visualizations",
        "Interactive Dashboards",
        "Build a Business Intelligence Dashboard"
    ],

    "Data Visualization": [
        "Visualization Fundamentals",
        "Understanding Charts and Graphs",
        "Matplotlib Basics",
        "Seaborn Basics",
        "Dashboard Design",
        "Create a Data Visualization Project"
    ]
}

def generate_learning_path(recommended_skills):

    learning_plan = {}

    for skill in recommended_skills:

        if skill in LEARNING_PATHS:

            learning_plan[skill] = LEARNING_PATHS[skill]

        else:

            learning_plan[skill] = [
                "Introduction to " + skill,
                "Learn the Fundamentals",
                "Practice Basic Concepts",
                "Work on Practical Exercises",
                "Build a Real-World Project"
            ]

    return learning_plan

if __name__ == "__main__":

    recommended_skills = [
        "Excel",
        "Power BI",
        "Statistics"
    ]

    learning_plan = generate_learning_path(
        recommended_skills
    )

    print("\nPersonalized Learning Plan")

    for skill, topics in learning_plan.items():

        print("\nLearning Path for", skill)

        for step_number, topic in enumerate(topics, start=1):

            print(step_number, ".", topic)