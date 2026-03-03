from __future__ import annotations

from src.domain.models import JobApplication, Recommendation
from src.domain.scoring import score_job


def recommend_next_action(job: JobApplication) -> Recommendation:
    score = score_job(job).score
    if job.status in {"offer", "rejected"}:
        return Recommendation(job_id=job.id, confidence="high", action="Archive and track outcome")

    if score >= 80:
        action = "Prioritize application and tailor outreach this week"
        confidence = "high"
    elif score >= 60:
        action = "Prepare resume variant and apply soon"
        confidence = "medium"
    else:
        action = "Keep in backlog and monitor for stronger fit"
        confidence = "low"

    return Recommendation(job_id=job.id, confidence=confidence, action=action)