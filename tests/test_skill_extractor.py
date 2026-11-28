
import pandas as pd

from ml.skill_extractor import extract_skills

# Load dataset
df = pd.read_csv("datasets/sample_resumes.csv")

# Overall evaluation counters
true_positives = 0
false_positives = 0
false_negatives = 0

for _, row in df.iterrows():

    actual_skills = set(row["actual_skills"].split(";"))

    predicted_skills = set(
        extract_skills(row["resume_text"])
    )

    # Compare actual and predicted skills
    tp = actual_skills & predicted_skills
    fp = predicted_skills - actual_skills
    fn = actual_skills - predicted_skills

    true_positives += len(tp)
    false_positives += len(fp)
    false_negatives += len(fn)

    print(f"\nResume ID: {row['resume_id']}")
    print("Correct:", tp)
    print("Incorrect:", fp)
    print("Missed:", fn)

# Calculate evaluation metrics
precision = (
    true_positives / (true_positives + false_positives)
    if true_positives + false_positives else 0
)

recall = (
    true_positives / (true_positives + false_negatives)
    if true_positives + false_negatives else 0
)

f1_score = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

print("\n========== MODEL EVALUATION ==========")
print("True Positives:", true_positives)
print("False Positives:", false_positives)
print("False Negatives:", false_negatives)

print(f"Precision: {precision * 100:.2f}%")
print(f"Recall:    {recall * 100:.2f}%")
print(f"F1 Score:  {f1_score * 100:.2f}%")
