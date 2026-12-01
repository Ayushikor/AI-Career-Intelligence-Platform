import json

from sqlalchemy.orm import Session

from backend import models


def create_candidate(
    db: Session,
    filename: str,
    resume_skills: list,
    required_skills: list,
    match_percentage: float,
    readiness_score: float,
    analysis_result: dict
):
    candidate = models.Candidate(
        filename=filename,
        resume_skills=", ".join(resume_skills),
        required_skills=", ".join(required_skills),
        match_percentage=match_percentage,
        readiness_score=readiness_score
    )

    db.add(candidate)
    db.flush()

    candidate_analysis = models.CandidateAnalysis(
        candidate_id=candidate.id,
        analysis_json=json.dumps(analysis_result)
    )

    db.add(candidate_analysis)
    db.commit()
    db.refresh(candidate)

    return candidate


def get_candidates(db: Session):
    return db.query(models.Candidate).all()


def get_candidate_analysis(db: Session, candidate_id: int):
    return db.query(models.CandidateAnalysis).filter(
        models.CandidateAnalysis.candidate_id == candidate_id
    ).first()

def update_candidate_analysis(
    db: Session,
    candidate_id: int,
    analysis_result: dict
):
    candidate_analysis = get_candidate_analysis(db, candidate_id)

    if candidate_analysis is None:
        return None

    candidate_analysis.analysis_json = json.dumps(analysis_result)

    db.commit()
    db.refresh(candidate_analysis)

    return candidate_analysis