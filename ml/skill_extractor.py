
import re

# Step 1: Define our skill dictionary
SKILL_DICTIONARY = {
    "Python": ["python"],
    "SQL": ["sql", "structured query language"],
    "Machine Learning": ["machine learning", "ml"],
    "Data Analysis": [
    "data analysis",
    "data analytics",
    "data analyst"
],
    "Natural Language Processing": [
        "natural language processing",
        "nlp"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "React": ["react", "react.js"],
    "FastAPI": ["fastapi"],
    "PostgreSQL": ["postgresql", "postgres"],
    "Git": ["git"],
    "Docker": ["docker"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Visualization": ["data visualization", "data viz"],
    "AWS": ["aws", "amazon web services"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html"],
    "CSS": ["css"],
    "Deep Learning": ["deep learning"],
    "Computer Vision": ["computer vision"],
    "Big Data": ["big data"]
}


# Step 2: Create the skill extraction function
def extract_skills(resume_text):

    extracted_skills = []

    # Convert resume text to lowercase
    text = resume_text.lower()

    # Check every skill and its alternative names
    for skill, aliases in SKILL_DICTIONARY.items():

        for alias in aliases:

            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):
                extracted_skills.append(skill)
                break

    return extracted_skills


# Step 3: Test the function
if __name__ == "__main__":

    sample_resume = """
    I have experience in Python, SQL, and machine learning.
    I have worked on data analysis projects using Pandas,
    NumPy, and Scikit-learn.
    I also have knowledge of natural language processing.
    """

    skills = extract_skills(sample_resume)

    print("Extracted Skills:")
    for skill in skills:
        print("-", skill)
