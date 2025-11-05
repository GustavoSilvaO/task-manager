import pytest
from src.repository import InMemoryTaskRepository

@pytest.fixture
def repo():
    return InMemoryTaskRepository()

def test_create_and_get(repo):
    t = repo.create('T1', 'desc')
    assert t.id == 1
    assert repo.get(1).title == 'T1'

def test_update(repo):
    t = repo.create('T2')
    repo.update(t.id, title='T2-up')
    assert repo.get(t.id).title == 'T2-up'

def test_delete(repo):
    t = repo.create('T3')
    ok = repo.delete(t.id)
    assert ok is True
    assert repo.get(t.id) is None
