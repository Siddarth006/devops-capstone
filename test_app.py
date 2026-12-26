import os
from app import app


def test_home_route_uses_temporary_data_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))

    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"You have visited this page 1 times." in response.data

    visits_file = tmp_path / "visits.txt"
    assert visits_file.exists()
    assert visits_file.read_text() == "1"
