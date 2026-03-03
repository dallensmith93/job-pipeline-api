from datetime import UTC, datetime

from src.domain.models import JobApplication
from src.domain.recommendations import recommend_next_action
from src.domain.scoring import score_job


def make_job(**kwargs) -> JobApplication:
    base = {
        "id": "job-test",
        "created_at": datetime.now(UTC),
        "updated_at": datetime.now(UTC),
        "company": "Acme",
        "role": "Senior Backend Python Engineer",
        "location": "Remote",
        "salary_min": 130000,
        "salary_max": 180000,
        "remote": True,
        "source": "referral",
        "notes": "FastAPI platform AI workflows",
        "status": "saved",
    }
    base.update(kwargs)
    return JobApplication(**base)


def test_scoring_high_fit() -> None:
    job = make_job()
    result = score_job(job)
    assert result.score >= 80
    assert len(result.reasons) > 0


def test_scoring_low_fit() -> None:
    job = make_job(role="Office Assistant", notes="manual filing", salary_max=60000, remote=False, source="unknown")
    result = score_job(job)
    assert result.score < 70


def test_recommendation_changes_by_score() -> None:
    high = make_job()
    low = make_job(role="Generalist", notes="", salary_max=70000, remote=False, source="unknown")

    high_rec = recommend_next_action(high)
    low_rec = recommend_next_action(low)

    assert high_rec.confidence in {"high", "medium"}
    assert low_rec.confidence in {"medium", "low"}
