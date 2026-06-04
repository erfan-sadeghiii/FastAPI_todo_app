
# def test_login_response_tobe_200(anon_client):
#     payload ={
#         "username":"erfan",
#         "password":"12345"
#     }

#     response = anon_client.post("/login",json=payload)
#     assert response.status_code == 200

# def test_login_response_tobe_400(anon_client):
#     payload ={
#         "username":"erfan",
#         "password":"12345fffbfb"
#     }

#     response = anon_client.post("/login",json=payload)
#     assert response.status_code == 400