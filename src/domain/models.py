from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field

JobStatus = Literal["saved", "applied", "interview", "offer", "rejected"]


class JobCreate(BaseModel):
    company: str = Field(min_length=1)
    role: str = Field(min_length=1)
    location: str = Field(min_length=1)
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    remote: bool = False
    source: str = Field(default="unknown")
    notes: str | None = None


class JobUpdate(BaseModel):
    role: str | None = None
    location: str | None = None
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    remote: bool | None = None
    notes: str | None = None


class JobStatusUpdate(BaseModel):
    status: JobStatus


class JobApplication(BaseModel):
    id: str
    created_at: datetime
    updated_at: datetime
    company: str
    role: str
    location: str
    salary_min: int | None = None
    salary_max: int | None = None
    remote: bool
    source: str
    notes: str | None = None
    status: JobStatus = "saved"


class JobScore(BaseModel):
    score: float
    reasons: list[str]


class Recommendation(BaseModel):
    job_id: str
    confidence: Literal["high", "medium", "low"]
    action: str


class ContentRequest(BaseModel):
    recruiter_name: str | None = None
    hiring_manager_name: str | None = None


class GeneratedContent(BaseModel):
    outreach_message: str
    cover_letter_snippet: str


class PipelineSummary(BaseModel):
    date: date
    total_jobs: int
    by_status: dict[str, int]
    average_score: float