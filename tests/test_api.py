import pytest
from src.app import app, repo

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        repo._tasks = {}
        repo._next_id = 1
        yield c

def test_create_task_api(client):
    resp = client.post('/tasks', json={'title': 'API Task', 'description': 'x'})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data['title'] == 'API Task'
