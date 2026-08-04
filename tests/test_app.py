from app import app
import pytest


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_list_items_empty(client):
    response = client.get("/api/items")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_item(client):
    response = client.post("/api/items", json={"name": "test"})
    assert response.status_code == 201
    assert response.get_json()["name"] == "test"


def test_create_item_missing_name(client):
    response = client.post("/api/items", json={})
    assert response.status_code == 400


def test_get_missing_item(client):
    response = client.get("/api/items/99")
    assert response.status_code == 404


def test_delete_item(client):
    client.post("/api/items", json={"name": "temp"})
    response = client.delete("/api/items/1")
    assert response.status_code == 200
    assert response.get_json()["id"] == 1
