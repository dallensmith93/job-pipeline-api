from __future__ import annotations

from src.domain.models import GeneratedContent, JobApplication


def build_outreach(job: JobApplication, recruiter_name: str | None = None) -> str:
    greeting = f"Hi {recruiter_name}," if recruiter_name else "Hi there,"
    return (
        f"{greeting} I am excited about the {job.role} role at {job.company}. "
        f"I have hands-on experience delivering production systems and would value a short conversation."
    )


def build_cover_letter_snippet(job: JobApplication, hiring_manager_name: str | None = None) -> str:
    salutation = f"Dear {hiring_manager_name}," if hiring_manager_name else "Dear Hiring Manager,"
    return (
        f"{salutation} I am applying for the {job.role} position at {job.company}. "
        f"My background aligns with the role's delivery needs, and I can contribute quickly in {job.location}."
    )


def generate_content(job: JobApplication, recruiter_name: str | None = None, hiring_manager_name: str | None = None) -> GeneratedContent:
    return GeneratedContent(
        outreach_message=build_outreach(job, recruiter_name=recruiter_name),
        cover_letter_snippet=build_cover_letter_snippet(job, hiring_manager_name=hiring_manager_name),
    )