from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import tempfile
import os
from ml.candidate_skill_analyzer import analyze_candidate

# Create FastAPI application
app = FastAPI(
    title="AI Career Intelligence Platform",
    description="An AI-powered career analysis and adaptive learning platform",
    version="1.0.0"
)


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
    job_description: str = Form(...)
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

        # Analyze the uploaded resume against the job description
        result = analyze_candidate(temp_path, job_description)

        if result is None:
            raise HTTPException(
                status_code=422,
                detail="Could not analyze the uploaded resume."
            )

        return result

    finally:
        # Delete the temporary PDF after analysis
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)