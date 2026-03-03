from __future__ import annotations

from datetime import date

from fastapi import APIRouter, HTTPException, Query

from src.domain.models import ContentRequest, JobApplication, JobCreate, JobStatusUpdate, JobUpdate, PipelineSummary
from src.domain.recommendations import recommend_next_action
from src.domain.scoring import score_job
from src.domain.storage import store
from src.domain.templates import generate_content

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("", response_model=JobApplication)
def create_job(payload: JobCreate) -> JobApplication:
    return store.create(payload)


@router.get("", response_model=list[JobApplication])
def list_jobs(status: str | None = Query(default=None)) -> list[JobApplication]:
    return store.list(status=status)


@router.get("/{job_id}", response_model=JobApplication)
def get_job(job_id: str) -> JobApplication:
    job = store.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.patch("/{job_id}", response_model=JobApplication)
def update_job(job_id: str, payload: JobUpdate) -> JobApplication:
    job = store.update(job_id, payload)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.patch("/{job_id}/status", response_model=JobApplication)
def update_status(job_id: str, payload: JobStatusUpdate) -> JobApplication:
    job = store.update_status(job_id, payload.status)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get("/{job_id}/score")
def job_score(job_id: str) -> dict:
    job = store.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return score_job(job).model_dump()


@router.get("/{job_id}/recommendation")
def job_recommendation(job_id: str) -> dict:
    job = store.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return recommend_next_action(job).model_dump()


@router.post("/{job_id}/content")
def job_content(job_id: str, payload: ContentRequest) -> dict:
    job = store.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return generate_content(
        job,
        recruiter_name=payload.recruiter_name,
        hiring_manager_name=payload.hiring_manager_name,
    ).model_dump()


@router.get("/analysis/summary", response_model=PipelineSummary)
def summary() -> PipelineSummary:
    raw = store.summary(date.today())
    jobs = store.list()
    if jobs:
        avg = sum(score_job(job).score for job in jobs) / len(jobs)
    else:
        avg = 0.0
    return PipelineSummary(
        date=raw["date"],
        total_jobs=raw["total_jobs"],
        by_status=raw["by_status"],
        average_score=round(avg, 1),
    )