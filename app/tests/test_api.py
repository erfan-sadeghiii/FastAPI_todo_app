#  you have to use this name template  for your test :
#  - "test_<FILENAME>"
#  - "test_<FUNCNAME>"


from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == "hello"


def test_for_equality():
    assert 1 == 1

def test_for_double_equality():
    assert 1 == 1
    # assert 1 == 2 , "failed due to not being equal to 2"


