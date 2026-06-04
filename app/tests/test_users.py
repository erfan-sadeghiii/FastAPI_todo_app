# def test_login_response_tobe_400(anon_client):
#     payload = {"username": "erfan", "password": "12345fffbfb"}

#     response = anon_client.post("/login", json=payload)
#     assert response.status_code == 400


# def test_login_response_tobe_200(anon_client,):
#     payload = {"username": "erfan", "password": "12345"}

#     response = anon_client.post("/login", json=payload)
#     assert response.status_code == 200


def test_login_response_tobe_200(anon_client, generate_mock_data):
    user = generate_mock_data  # Get the user created by the fixture
    payload = {
        "username": user.username,  # Use the actual username from fixture
        "password": "123456"        # Use the password from fixture
    }
    
    response = anon_client.post("/login", json=payload)
    assert response.status_code == 200
    assert "access" in response.json()


def test_login_response_tobe_400(anon_client):
    payload = {
        "username": "nonexistent_user",
        "password": "wrong_password"
    }
    
    response = anon_client.post("/login", json=payload)
    assert response.status_code == 400





def test_register_response_201(anon_client):
    payload = {
        "username": "mr.bin",
        "password": "12345678",
        "password_confirm": "12345678",
    }

    response = anon_client.post("/register", json=payload)
    assert response.status_code == 201


def test_tasks_list_response_401(anon_client):
    response = anon_client.get("/tasks")
    assert response.status_code == 401
