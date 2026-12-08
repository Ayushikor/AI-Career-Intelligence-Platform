
import tempfile
import os
import json

from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr, Field

from backend import crud
from backend.database import get_db
from backend.crud import get_user_by_email, create_user
from backend.auth import (
    verify_password,
    create_access_token,
    get_current_user
)
from backend.models import User

from ml.candidate_skill_analyzer import analyze_candidate
from ml.mock_interview_generator import generate_interview_questions
from ml.interview_answer_evaluator import evaluate_interview_answer

from ml.learning_progress_tracker import (
    mark_topic_completed,
    track_learning_progress,
    calculate_overall_progress,
    generate_progress_summary
)


app = FastAPI(
    title="AI Career Intelligence Platform",
    description="An AI-powered career analysis and adaptive learning platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


class TopicCompletionRequest(BaseModel):
    skill: str
    topic: str


class InterviewAnswerRequest(BaseModel):
    question: str
    answer: str
    skill: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Career Intelligence Platform!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Career Intelligence API is operational"
    }


@app.get("/analyze-candidate")
def candidate_analysis():
    pdf_path = "datasets/Alex Johnson - Data Analyst Resume.pdf"

    job_description = """
    We are looking for a Data Analyst with strong Python
    and SQL skills.

    Candidates should have experience with Pandas, NumPy,
    Excel, Power BI, Statistics, and Data Visualization.

    Knowledge of Machine Learning and Tableau is a plus.
    """

    result = analyze_candidate(pdf_path, job_description)

    if result is None:
        return {
            "error": "Could not analyze candidate resume"
        }

    return result


@app.post("/upload-resume")
async def upload_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    contents = await resume.read()

    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be 5 MB or smaller."
        )

    if not contents.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file does not appear to be a valid PDF."
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(contents)
            temp_path = temp_file.name

        result = analyze_candidate(temp_path, job_description)

        if result is None:
            raise HTTPException(
                status_code=422,
                detail="Could not analyze the uploaded resume."
            )

        saved_candidate = crud.create_candidate(
            db=db,
            user_id=current_user.id,
            filename=resume.filename,
            resume_skills=result["resume_skills"],
            required_skills=result["required_skills"],
            match_percentage=result["match_percentage"],
            readiness_score=result["readiness_score"],
            analysis_result=result
        )

        result["candidate_id"] = saved_candidate.id

        return result

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@app.get("/candidates/{candidate_id}/analysis")
def get_candidate_analysis(
    candidate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    candidate = crud.get_candidate_for_user(
        db,
        candidate_id,
        current_user.id
    )

    if candidate is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found."
        )

    saved_analysis = crud.get_candidate_analysis(db, candidate_id)

    if saved_analysis is None:
        raise HTTPException(
            status_code=404,
            detail="No detailed analysis exists for this candidate."
        )

    return json.loads(saved_analysis.analysis_json)


@app.put("/candidates/{candidate_id}/progress")
def complete_learning_topic(
    candidate_id: int,
    request: TopicCompletionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    candidate = crud.get_candidate_for_user(
        db,
        candidate_id,
        current_user.id
    )

    if candidate is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found."
        )

    saved_analysis = crud.get_candidate_analysis(db, candidate_id)

    if saved_analysis is None:
        raise HTTPException(
            status_code=404,
            detail="No detailed analysis exists for this candidate."
        )

    analysis = json.loads(saved_analysis.analysis_json)
    learning_plan = analysis.get("learning_plan", {})

    if request.skill not in learning_plan:
        raise HTTPException(
            status_code=400,
            detail="Skill was not found in this learning plan."
        )

    if request.topic not in learning_plan[request.skill]:
        raise HTTPException(
            status_code=400,
            detail="Topic was not found for this skill."
        )

    completed_topics = analysis.get("completed_topics", {})

    completed_topics = mark_topic_completed(
        request.skill,
        request.topic,
        learning_plan,
        completed_topics
    )

    analysis["completed_topics"] = completed_topics

    progress_report = track_learning_progress(
        learning_plan,
        completed_topics
    )

    analysis["progress_report"] = progress_report
    analysis["overall_progress"] = calculate_overall_progress(
        learning_plan,
        completed_topics
    )
    analysis["progress_summary"] = generate_progress_summary(
        progress_report
    )

    crud.update_candidate_analysis(
        db,
        candidate_id,
        analysis
    )

    return {
        "message": "Learning topic marked as completed.",
        "progress_report": analysis["progress_report"],
        "overall_progress": analysis["overall_progress"],
        "progress_summary": analysis["progress_summary"]
    }


@app.get("/candidates/{candidate_id}/interview-questions")
def get_interview_questions(
    candidate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    candidate = crud.get_candidate_for_user(
        db,
        candidate_id,
        current_user.id
    )

    if candidate is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found."
        )

    saved_analysis = crud.get_candidate_analysis(db, candidate_id)

    if saved_analysis is None:
        raise HTTPException(
            status_code=404,
            detail="No detailed analysis exists for this candidate."
        )

    analysis = json.loads(saved_analysis.analysis_json)
    missing_skills = analysis.get("missing_skills", [])

    questions = generate_interview_questions(missing_skills)

    return {
        "candidate_id": candidate_id,
        "focus_skills": missing_skills,
        "questions": questions
    }


@app.post("/evaluate-interview-answer")
def evaluate_answer(request: InterviewAnswerRequest):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Interview question cannot be empty."
        )

    if not request.answer.strip():
        raise HTTPException(
            status_code=400,
            detail="Interview answer cannot be empty."
        )

    try:
        evaluation = evaluate_interview_answer(
            question=request.question,
            answer=request.answer,
            skill=request.skill
        )

        return {
            "skill": request.skill,
            "question": request.question,
            "evaluation": evaluation
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Interview evaluation failed."
        )


@app.post("/register")
def register_user(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email is already registered"
        )

    new_user = create_user(
        db=db,
        full_name=user.full_name,
        email=user.email,
        password=user.password
    )

    return {
        "message": "User registered successfully",
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email
        }
    }


@app.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    existing_user = get_user_by_email(db, user.email)

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    password_valid = verify_password(
        user.password,
        existing_user.hashed_password
    )

    if not password_valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": str(existing_user.id)}
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": existing_user.id,
            "full_name": existing_user.full_name,
            "email": existing_user.email
        }
    }


@app.get("/profile")
def get_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email
    }
