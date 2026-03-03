from __future__ import annotations

from datetime import UTC, date, datetime
from threading import Lock
from uuid import uuid4

from src.domain.models import JobApplication, JobCreate, JobUpdate


class JobStore:
    def __init__(self) -> None:
        self._lock = Lock()
        self._jobs: dict[str, JobApplication] = {}

    def reset(self) -> None:
        with self._lock:
            self._jobs.clear()

    def create(self, payload: JobCreate) -> JobApplication:
        now = datetime.now(UTC)
        job = JobApplication(
            id=f"job-{uuid4().hex[:10]}",
            created_at=now,
            updated_at=now,
            status="saved",
            **payload.model_dump(),
        )
        with self._lock:
            self._jobs[job.id] = job
        return job

    def list(self, status: str | None = None) -> list[JobApplication]:
        with self._lock:
            rows = list(self._jobs.values())
        if status:
            rows = [row for row in rows if row.status == status]
        return sorted(rows, key=lambda row: row.updated_at, reverse=True)

    def get(self, job_id: str) -> JobApplication | None:
        with self._lock:
            return self._jobs.get(job_id)

    def update(self, job_id: str, payload: JobUpdate) -> JobApplication | None:
        with self._lock:
            current = self._jobs.get(job_id)
            if not current:
                return None
            data = current.model_dump()
            for key, value in payload.model_dump(exclude_unset=True).items():
                data[key] = value
            data["updated_at"] = datetime.now(UTC)
            updated = JobApplication(**data)
            self._jobs[job_id] = updated
        return updated

    def update_status(self, job_id: str, status: str) -> JobApplication | None:
        with self._lock:
            current = self._jobs.get(job_id)
            if not current:
                return None
            data = current.model_dump()
            data["status"] = status
            data["updated_at"] = datetime.now(UTC)
            updated = JobApplication(**data)
            self._jobs[job_id] = updated
        return updated

    def summary(self, as_of: date) -> dict:
        rows = self.list()
        counts: dict[str, int] = {"saved": 0, "applied": 0, "interview": 0, "offer": 0, "rejected": 0}
        for row in rows:
            counts[row.status] = counts.get(row.status, 0) + 1
        return {
            "date": as_of,
            "total_jobs": len(rows),
            "by_status": counts,
        }


store = JobStore()
