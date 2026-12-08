
import json

import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.main import app
from backend.database import Base, get_db
from backend import models


# Create an isolated SQLite database for testing.
TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(test_db, monkeypatch):
    def override_get_db():
        yield test_db

    app.dependency_overrides[get_db] = override_get_db

    def fake_analyze_candidate(pdf_path, job_description):
        return {
            "resume_skills": ["Python", "SQL"],
            "required_skills": ["Python", "SQL", "Machine Learning"],
            "match_percentage": 66.67,
            "readiness_score": 70.0,
            "missing_skills": ["Machine Learning"]
        }

    monkeypatch.setattr(
        "backend.main.analyze_candidate",
        fake_analyze_candidate
    )

    with TestClient(app) as test_client:
        # Register a test user.
        register_response = test_client.post(
            "/register",
            json={
                "full_name": "Test User",
                "email": "pytest@example.com",
                "password": "TestPassword123"
            }
        )

        assert register_response.status_code == 200

        # Log in and obtain a fresh token.
        login_response = test_client.post(
            "/login",
            json={
                "email": "pytest@example.com",
                "password": "TestPassword123"
            }
        )

        assert login_response.status_code == 200

        token = login_response.json()["access_token"]

        # Automatically authenticate protected requests.
        test_client.headers.update({
            "Authorization": f"Bearer {token}"
        })

        yield test_client

    app.dependency_overrides.clear()


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_analyze_candidate_endpoint(client):
    response = client.get("/analyze-candidate")
    assert response.status_code == 200


def test_upload_rejects_non_pdf_file(client):
    response = client.post(
        "/upload-resume",
        files={
            "resume": ("resume.txt", b"This is not a PDF", "text/plain")
        },
        data={"job_description": "Python developer"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Please upload a PDF file."


def test_upload_rejects_file_larger_than_5_mb(client):
    large_file = b"%PDF-" + (b"A" * (5 * 1024 * 1024))

    response = client.post(
        "/upload-resume",
        files={
            "resume": ("large_resume.pdf", large_file, "application/pdf")
        },
        data={"job_description": "Python developer"}
    )

    assert response.status_code == 413
    assert response.json()["detail"] == "PDF must be 5 MB or smaller."


def test_upload_rejects_invalid_pdf_signature(client):
    response = client.post(
        "/upload-resume",
        files={
            "resume": (
                "invalid_resume.pdf",
                b"This is not a real PDF file",
                "application/pdf"
            )
        },
        data={"job_description": "Python developer"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "The uploaded file does not appear to be a valid PDF."
    )


def test_successful_resume_upload_and_database_save(client, test_db):
    fake_pdf = b"%PDF-1.4\nFake PDF content for testing"

    response = client.post(
        "/upload-resume",
        files={
            "resume": (
                "test_resume.pdf",
                fake_pdf,
                "application/pdf"
            )
        },
        data={"job_description": "Python developer"}
    )

    assert response.status_code == 200

    result = response.json()

    assert "candidate_id" in result
    assert result["resume_skills"] == ["Python", "SQL"]

    saved_candidate = test_db.query(models.Candidate).filter(
        models.Candidate.id == result["candidate_id"]
    ).first()

    assert saved_candidate is not None
    assert saved_candidate.filename == "test_resume.pdf"
    assert saved_candidate.user_id == 1

    saved_analysis = test_db.query(models.CandidateAnalysis).filter(
        models.CandidateAnalysis.candidate_id == result["candidate_id"]
    ).first()

    assert saved_analysis is not None


@pytest.fixture
def candidate_with_learning_plan(test_db):
    # Find the authenticated test user.
    test_user = test_db.query(models.User).filter_by(
        email="pytest@example.com"
    ).first()

    assert test_user is not None

    candidate = models.Candidate(
        user_id=test_user.id,
        filename="learning_test.pdf",
        resume_skills="Python, SQL",
        required_skills="Python, SQL",
        match_percentage=100.0,
        readiness_score=90.0
    )

    test_db.add(candidate)
    test_db.flush()

    analysis = {
        "learning_plan": {
            "Python": [
                "Python Basics",
                "Functions",
                "Object-Oriented Programming"
            ]
        },
        "completed_topics": {}
    }

    saved_analysis = models.CandidateAnalysis(
        candidate_id=candidate.id,
        analysis_json=json.dumps(analysis)
    )

    test_db.add(saved_analysis)
    test_db.commit()

    return candidate.id


def test_complete_learning_topic(
    client,
    test_db,
    candidate_with_learning_plan
):
    candidate_id = candidate_with_learning_plan

    response = client.put(
        f"/candidates/{candidate_id}/progress",
        json={
            "skill": "Python",
            "topic": "Python Basics"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == (
        "Learning topic marked as completed."
    )

    saved_analysis = test_db.query(
        models.CandidateAnalysis
    ).filter_by(candidate_id=candidate_id).first()

    analysis = json.loads(saved_analysis.analysis_json)

    assert "Python Basics" in analysis["completed_topics"]["Python"]


def test_duplicate_learning_completion(
    client,
    test_db,
    candidate_with_learning_plan
):
    candidate_id = candidate_with_learning_plan

    payload = {
        "skill": "Python",
        "topic": "Python Basics"
    }

    first_response = client.put(
        f"/candidates/{candidate_id}/progress",
        json=payload
    )

    second_response = client.put(
        f"/candidates/{candidate_id}/progress",
        json=payload
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    saved_analysis = test_db.query(
        models.CandidateAnalysis
    ).filter_by(candidate_id=candidate_id).first()

    analysis = json.loads(saved_analysis.analysis_json)

    assert analysis["completed_topics"]["Python"].count(
        "Python Basics"
    ) == 1


def test_progress_rejects_unknown_skill(
    client,
    candidate_with_learning_plan
):
    candidate_id = candidate_with_learning_plan

    response = client.put(
        f"/candidates/{candidate_id}/progress",
        json={
            "skill": "Java",
            "topic": "Java Basics"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Skill was not found in this learning plan."
    )


def test_progress_rejects_unknown_topic(
    client,
    candidate_with_learning_plan
):
    candidate_id = candidate_with_learning_plan

    response = client.put(
        f"/candidates/{candidate_id}/progress",
        json={
            "skill": "Python",
            "topic": "Advanced Robotics"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Topic was not found for this skill."
    )


def test_successful_interview_answer_evaluation(client, monkeypatch):
    def fake_evaluate(question, answer, skill):
        return {
            "score": 85,
            "technical_accuracy": "Correct explanation.",
            "completeness": "Good coverage.",
            "clarity": "Clear answer.",
            "strengths": ["Good understanding"],
            "improvements": ["Add a practical example"],
            "overall_feedback": "Good answer.",
            "suggested_answer": "A stronger example answer."
        }

    monkeypatch.setattr(
        "backend.main.evaluate_interview_answer",
        fake_evaluate
    )

    response = client.post(
        "/evaluate-interview-answer",
        json={
            "question": "What is Python?",
            "answer": "Python is a high-level programming language.",
            "skill": "Python"
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["skill"] == "Python"
    assert result["evaluation"]["score"] == 85
    assert "strengths" in result["evaluation"]
    assert "improvements" in result["evaluation"]


def test_interview_evaluation_rejects_empty_question(client):
    response = client.post(
        "/evaluate-interview-answer",
        json={
            "question": "   ",
            "answer": "Python is a programming language.",
            "skill": "Python"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Interview question cannot be empty."
    )


def test_interview_evaluation_rejects_empty_answer(client):
    response = client.post(
        "/evaluate-interview-answer",
        json={
            "question": "What is Python?",
            "answer": "   ",
            "skill": "Python"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Interview answer cannot be empty."
    )


def test_interview_evaluation_handles_evaluator_failure(
    client,
    monkeypatch
):
    def fake_evaluate_failure(question, answer, skill):
        raise RuntimeError("Test evaluator error")

    monkeypatch.setattr(
        "backend.main.evaluate_interview_answer",
        fake_evaluate_failure
    )

    response = client.post(
        "/evaluate-interview-answer",
        json={
            "question": "What is Python?",
            "answer": "Python is a programming language.",
            "skill": "Python"
        }
    )

    assert response.status_code == 500
    assert "Interview evaluation failed" in response.json()["detail"]
