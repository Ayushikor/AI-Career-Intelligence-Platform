from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

import tempfile
import os
import json

from backend import crud, models
from backend.database import get_db

from ml.candidate_skill_analyzer import analyze_candidate
from ml.mock_interview_generator import generate_interview_questions
from ml.interview_answer_evaluator import evaluate_interview_answer

from ml.learning_progress_tracker import (
    mark_topic_completed,
    track_learning_progress,
    calculate_overall_progress,
    generate_progress_summary
)

# Create FastAPI application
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
    db: Session = Depends(get_db)
):
    # Check whether the uploaded file is a PDF
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    # Read the uploaded file
    contents = await resume.read()

    # Check file size (maximum 5 MB)
    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be 5 MB or smaller."
        )

    # Check whether the file has a PDF signature
    if not contents.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file does not appear to be a valid PDF."
        )

    temp_path = None

    try:
        # Save the uploaded PDF temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(contents)
            temp_path = temp_file.name

        # Analyze the uploaded resume
        result = analyze_candidate(temp_path, job_description)

        if result is None:
            raise HTTPException(
                status_code=422,
                detail="Could not analyze the uploaded resume."
            )

        # Save the candidate and complete analysis in the database
        saved_candidate = crud.create_candidate(
            db=db,
            filename=resume.filename,
            resume_skills=result["resume_skills"],
            required_skills=result["required_skills"],
            match_percentage=result["match_percentage"],
            readiness_score=result["readiness_score"],
            analysis_result=result
        )

        # Include the database ID in the API response
        result["candidate_id"] = saved_candidate.id

        return result

    finally:
        # Delete the temporary PDF after analysis
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)



@app.get("/candidates/{candidate_id}/analysis")
def get_candidate_analysis(
    candidate_id: int,
    db: Session = Depends(get_db)
):
    saved_analysis = crud.get_candidate_analysis(
        db,
        candidate_id
    )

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
    db: Session = Depends(get_db)
):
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
    db: Session = Depends(get_db)
):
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

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Interview evaluation failed: {str(error)}"
        )
