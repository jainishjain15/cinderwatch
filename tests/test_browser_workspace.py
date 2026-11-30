"""The standalone workspace must be public while evidence APIs stay protected."""
from fastapi.testclient import TestClient
from backend.app.main import app


def test_workspace_mount_and_api_auth_boundary():
    # No lifespan: these requests require neither MongoDB nor model downloads.
    client = TestClient(app)
    page = client.get('/workspace/')
    assert page.status_code == 200
    assert 'CinderWatch' in page.text
    assert client.get('/workspace/app.js').status_code == 200
    assert client.get('/workspace/core.js').status_code == 200
    assert client.get('/workspace/missing-file.txt').status_code == 404
    assert client.get('/dashboard/metrics').status_code in (401, 403)
    assert client.get('/endpoint/scans').status_code in (401, 403)
