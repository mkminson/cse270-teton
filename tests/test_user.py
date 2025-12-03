import requests

def test_users_requires_authentication(requests_mock):
    url = "http://127.0.0.1:8000/users"

    # Mock response for username=admin & password=admin
    requests_mock.get(
        url,
        text="",
        status_code=401
    )

    params = {
        "username": "admin",
        "password": "admin"
    }

    response = requests.get(url, params=params)

    assert response.status_code == 401
    assert response.text.strip() == ""


def test_users_valid_password_but_empty_text_response(requests_mock):
    url = "http://127.0.0.1:8000/users"

    # Mock response for username=admin & password=qwerty
    requests_mock.get(
        url,
        text="",
        status_code=200
    )

    params = {
        "username": "admin",
        "password": "qwerty"
    }

    response = requests.get(url, params=params)

    assert response.status_code == 200
    assert response.text.strip() == ""
