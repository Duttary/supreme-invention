from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)

# Существующие пользователи
users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
]

def test_get_existed_user():
    '''Получение существующего пользователя'''
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    response = client.get(
        "/api/v1/user",
        params={'email': 'unknown@mail.com'}
    )

    assert response.status_code == 404
    assert response.json() == {'detail': 'User not found'}

def test_create_user_with_valid_email():
    new_user = {
        'name': 'Alex Smirnov',
        'email': 'alex.smirnov@mail.com'
    }

    response = client.post(
        "/api/v1/user",
        json=new_user
    )

    assert response.status_code == 201
    assert isinstance(response.json(), int)

    get_response = client.get(
        "/api/v1/user",
        params={'email': new_user['email']}
    )

    assert get_response.status_code == 200
    assert get_response.json()['name'] == new_user['name']
    assert get_response.json()['email'] == new_user['email']

def test_create_user_with_invalid_email():
    new_user = {
        'name': 'Another User',
        'email': users[0]['email']
    }

    response = client.post(
        "/api/v1/user",
        json=new_user
    )

    assert response.status_code == 409
    assert response.json() == {
        'detail': 'User with this email already exists'
    }


def test_delete_user():
    new_user = {
        'name': 'Delete User',
        'email': 'delete.user@mail.com'
    }

    client.post("/api/v1/user", json=new_user)

    response = client.delete(
        "/api/v1/user",
        params={'email': new_user['email']}
    )

    assert response.status_code == 204

    get_response = client.get(
        "/api/v1/user",
        params={'email': new_user['email']}
    )

    assert get_response.status_code == 404
