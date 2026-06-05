from fastapi.testclient import TestClient
from app.main import app

tester = TestClient(app)

def test_get():
    response = tester.get("/")
    assert response.status_code == 200
    assert response.json()["status"]=="running"

def test_health():
    response = tester.get("/health")
    assert response.status_code == 200
    assert response.json()["healthy"] == True

def test_add():
    response = tester.get("/add?a=10&b=10")
    assert response.status_code == 200
    assert response.json()["result"]==21