VALID = {"part_number": "D400", "name": "Washer M8", "category": "fasteners", "cost": 0.05}


def test_create_part(client):
    r = client.post("/parts", json=VALID)
    assert r.status_code == 201
    assert r.json() == VALID


def test_get_part(client):
    client.post("/parts", json=VALID)
    r = client.get("/parts/D400")
    assert r.status_code == 200
    assert r.json()["name"] == "Washer M8"


def test_get_missing_part_returns_404(client):
    r = client.get("/parts/Z999")
    assert r.status_code == 404


def test_invalid_data_returns_422(client):
    r = client.post("/parts", json={**VALID, "cost": -1})
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["body", "cost"]


def test_delete_part(client):
    client.post("/parts", json=VALID)
    r = client.delete("/parts/D400")
    assert r.status_code == 204
    assert client.get("/parts/D400").status_code == 404