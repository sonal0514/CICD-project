import pytest
from src.math import add
from src.app import app as flask_app

def test_add_numbers():
    assert add(2, 3) == 5.0
    assert add("4.5", "0.5") == 5.0

def test_add_raises_on_non_numeric():
    with pytest.raises(TypeError):
        add("a", 2)

@pytest.fixture
def client():
    flask_app.testing = True
    with flask_app.test_client() as c:
        yield c

def test_index_endpoint(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.json["message"].startswith("Hello from CICD-project")

def test_add_endpoint(client):
    res = client.get("/add?a=7&b=8")
    assert res.status_code == 200
    assert float(res.json["result"]) == 15.0
