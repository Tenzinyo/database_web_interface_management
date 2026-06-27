import pytest
from app import app, get_db_connection

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client
        
def test_homepage(client):
    response = client.get('/index')
    assert response.status_code == 200
    assert b"Student Data" in response.data

def test_student_api(client):
    response = client.get('/api/student')
    assert response.status_code == 200
    assert response.is_json 
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) <= 2
    
    if len(data)>0:
        assert "first_name" in data[0]
        assert "last_name" in data[0]
        assert "check_in_time" in data[0]

def test_route(client):
    response = client.get('/new_user')
    assert response.status_code == 200
    assert b"Add New User" in response.data

# Edge case: Test for invalid route
def test_invalid_route(client):
    response = client.get('/invalid_route')
    assert response.status_code == 404
