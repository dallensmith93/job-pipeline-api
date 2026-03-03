# job-pipeline-api

FastAPI service for tracking job applications, scoring opportunities, and generating outreach content.

## Features

- Job application CRUD and status transitions.
- Scoring engine with keyword/salary/source/remote signals.
- Recommendation logic for next action.
- Generated recruiter outreach + cover letter snippets.
- In-memory persistence for pipeline tracking.

## Endpoints

- `GET /health`
- `POST /dev/reset`
- `POST /jobs`
- `GET /jobs`
- `GET /jobs/{job_id}`
- `PATCH /jobs/{job_id}`
- `PATCH /jobs/{job_id}/status`
- `GET /jobs/{job_id}/score`
- `GET /jobs/{job_id}/recommendation`
- `POST /jobs/{job_id}/content`
- `GET /jobs/analysis/summary`

## Quickstart

```bash
cd my-project/api/job-pipeline-api
python -m pip install -e .[dev]
uvicorn src.app.main:app --reload
```

## Tests

```bash
python -m pytest -q
```