from __future__ import annotations

from src.domain.models import JobApplication, JobScore


TARGET_KEYWORDS = {
    "backend": 15,
    "python": 12,
    "fastapi": 10,
    "platform": 8,
    "infrastructure": 8,
    "ai": 6,
}


def score_job(job: JobApplication) -> JobScore:
    score = 35.0
    reasons: list[str] = []

    text = f"{job.role} {job.notes or ''}".lower()
    for keyword, points in TARGET_KEYWORDS.items():
        if keyword in text:
            score += points
            reasons.append(f"Matched keyword: {keyword}")

    if job.remote:
        score += 8
        reasons.append("Remote role")

    if job.salary_max and job.salary_max >= 150000:
        score += 15
        reasons.append("High compensation band")
    elif job.salary_max and job.salary_max >= 120000:
        score += 8
        reasons.append("Competitive compensation band")

    if job.source in {"referral", "recruiter"}:
        score += 10
        reasons.append("Warm sourcing channel")

    bounded = max(0.0, min(100.0, score))
    if not reasons:
        reasons.append("Baseline fit")
    return JobScore(score=round(bounded, 1), reasons=reasons)