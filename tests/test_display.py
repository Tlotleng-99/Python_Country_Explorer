def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.data == b"hello!"


def test_all_countries(client):
    response = client.get("/countries")
    assert response.status_code == 200


def test_get_country_by_id1(client):
    country = {
        "name": "Namibia",
        "capital": "Windhoek",
        "region": "Africa"
    }

    response = client.post("/countries", json=country)
    country_id = response.get_json()["id"]

    response = client.get(f"/countries/{country_id}")
    assert response.status_code == 200


def test_get_country_by_id2(client):
    response = client.get("/countries/99999")
    assert response.status_code == 404


def test_create_country(client):
    country = {
        "name": "Namibia",
        "capital": "Windhoek",
        "region": "Africa"
    }

    response = client.post("/countries", json=country)
    assert response.status_code == 201

    # Check for duplicate country
    response = client.post("/countries", json=country)
    assert response.status_code == 409


def test_update_country(client):
    country = {
        "name": "Update Test Country",
        "capital": "Test Capital",
        "region": "Africa"
    }

    response = client.post("/countries", json=country)
    assert response.status_code == 201

    country_id = response.get_json()["id"]

    updated_country = {
        "name": "Updated Country",
        "capital": "New Capital",
        "region": "Europe"
    }

    response = client.put(
        f"/countries/{country_id}",
        json=updated_country
    )

    assert response.status_code == 200


def test_delete_country(client):
    country = {
        "name": "Delete Test Country",
        "capital": "Gaborone",
        "region": "Africa"
    }

    response = client.post("/countries", json=country)
    assert response.status_code == 201

    country_id = response.get_json()["id"]

    response = client.delete(f"/countries/{country_id}")
    assert response.status_code == 200

    assert response.get_json()["message"] == \
        "Country has been deleted successfully"

    response = client.get(f"/countries/{country_id}")
    assert response.status_code == 404