import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("datasets/skill_proficiency.csv")


# Separate features and target
X = data.drop("proficiency", axis=1)
y = data["proficiency"]


# Encode categorical skill column
X = pd.get_dummies(X, columns=["skill"], dtype=int)


# Display prepared features
print("\nPrepared Features:")
print(X.head())

# Display target labels
print("\nTarget Labels:")
print(y.head())


# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# Train the model
model.fit(X_train, y_train)


# Predict proficiency levels
y_pred = model.predict(X_test)


# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)


print("\nActual Values:")
print(list(y_test))

print("\nPredicted Values:")
print(list(y_pred))

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")


# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Predict proficiency for a new candidate

def predict_proficiency(skill, experience_years,
                        projects, assessment_score):

    candidate = pd.DataFrame([{
        "skill": skill,
        "experience_years": experience_years,
        "projects": projects,
        "assessment_score": assessment_score
    }])

    # Encode candidate skill
    candidate = pd.get_dummies(
        candidate,
        columns=["skill"],
        dtype=int
    )

    # Match training feature columns
    candidate = candidate.reindex(
        columns=X.columns,
        fill_value=0
    )

    prediction = model.predict(candidate)

    return prediction[0]


# Test with a new candidate
new_prediction = predict_proficiency(
    skill="Python",
    experience_years=2,
    projects=4,
    assessment_score=75
)

print("\nNew Candidate Prediction:")
print("Skill: Python")
print("Predicted Proficiency:", new_prediction)