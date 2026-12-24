import pytest
import pytest
from app import app
import api


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code ==200
    assert response.data ==b"hello!"


def test_all_countries(client):
    response = client.get("/countries")
    assert response.status_code ==200

def test_get_country_by_id1(client):
    response = client.get("/countries/1")
    assert response.status_code ==200

def test_get_country_by_id2(client):
    response = client.get("/countries/2")
    assert response.status_code ==200


def test_create_country(client):
    country_data = {"name": 'Namibia',
                    "capital": 'Windhoek',
                    "region": 'Africa'}

    response = client.post("/countries", json = country_data)

    assert response.status_code ==409

def test_update_country(client):
    # Create a country to update
    country = {
        "name": "Test Country",
        "capital": "Test Capital",
        "region": "Africa"
    }

    response = client.post("/countries", json=country)
    assert response.status_code == 201

    # Update the country using its ID
    updated_country = {
        "name": "Updated Country",
        "capital": "New Capital",
        "region": "Europe"
    }

    response = client.put("/countries/1", json=updated_country)

    assert response.status_code == 200