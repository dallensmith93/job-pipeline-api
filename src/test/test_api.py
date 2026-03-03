from fastapi.testclient import TestClient

from src.app.main import app

client = TestClient(app)


def test_job_crud_and_status_flow() -> None:
    client.post('/dev/reset')
    created = client.post(
        '/jobs',
        json={
            'company': 'Acme',
            'role': 'Backend Engineer',
            'location': 'Remote',
            'salary_min': 120000,
            'salary_max': 170000,
            'remote': True,
            'source': 'recruiter',
            'notes': 'FastAPI platform work',
        },
    )
    assert created.status_code == 200
    job_id = created.json()['id']

    updated = client.patch(f'/jobs/{job_id}/status', json={'status': 'applied'})
    assert updated.status_code == 200
    assert updated.json()['status'] == 'applied'

    score = client.get(f'/jobs/{job_id}/score')
    assert score.status_code == 200
    assert score.json()['score'] >= 0

    recommendation = client.get(f'/jobs/{job_id}/recommendation')
    assert recommendation.status_code == 200
    assert 'action' in recommendation.json()

    content = client.post(f'/jobs/{job_id}/content', json={'recruiter_name': 'Taylor'})
    assert content.status_code == 200
    assert 'Taylor' in content.json()['outreach_message']