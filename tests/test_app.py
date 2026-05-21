"""Tests for the Flask sandbox app."""
import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_list_items_empty(client):
    resp = client.get("/items")
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_create_item(client):
    resp = client.post("/items", json={"name": "widget"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["name"] == "widget"
    assert "id" in data


def test_create_item_no_name(client):
    resp = client.post("/items", json={})
    assert resp.status_code == 400
