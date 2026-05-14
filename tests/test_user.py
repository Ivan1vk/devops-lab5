from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

users = [
    {'id': 1, 'name': 'Ivan Ivanov', 'email': 'i.i.ivanov@mail.com'},
    {'id': 2, 'name': 'Petr Petrov', 'email': 'p.p.petrov@mail.com'}
]

def test_get_existed_user():
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    response = client.get("/api/v1/user", params={'email': 'nonexistent@mail.com'})
    assert response.status_code == 404
    assert response.json()['detail'] == 'User not found'

def test_create_user_with_valid_email():
    new_user = {'name': 'Test User', 'email': 'test@mail.com'}
    response = client.post("/api/v1/user", json=new_user)
    assert response.status_code == 201
    user_id = response.json()
    assert isinstance(user_id, int)
    get_response = client.get("/api/v1/user", params={'email': 'test@mail.com'})
    assert get_response.status_code == 200
    assert get_response.json()['name'] == 'Test User'

def test_create_user_with_invalid_email():
    duplicate_user = {'name': 'Duplicate', 'email': 'i.i.ivanov@mail.com'}
    response = client.post("/api/v1/user", json=duplicate_user)
    assert response.status_code == 409
    assert 'already exists' in response.json()['detail']

def test_delete_user():
    user_to_delete = {'name': 'To Delete', 'email': 'delete@mail.com'}
    client.post("/api/v1/user", json=user_to_delete)
    delete_response = client.delete("/api/v1/user", params={'email': 'delete@mail.com'})
    assert delete_response.status_code == 204
    get_response = client.get("/api/v1/user", params={'email': 'delete@mail.com'})
    assert get_response.status_code == 404
