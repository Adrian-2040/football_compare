"""
test_api_integration.py
Testy integracyjne API. Uruchamiam całą aplikację (Flask + serwis +
repozytorium + baza SQLite), ale z tymczasową bazą, nie z football.db.
test_client() udaje przeglądarkę: wysyła zapytania bez uruchamiania serwera.
tmp_path to folder tymczasowy, który pytest sam tworzy i sprząta.
"""

import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    # Wspólny Arrange: aplikacja z nową, czystą bazą
    app = create_app(str(tmp_path / "test.db"))
    return app.test_client()


def test_api_players_returns_status_200(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/api/players")
    # Assert
    assert response.status_code == 200


def test_api_players_returns_30_players(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/api/players")
    players = response.get_json()
    # Assert
    assert len(players) == 30


def test_api_players_are_sorted_by_name(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/api/players")
    players = response.get_json()
    # Assert
    assert players[0]["name"] == "Achraf Hakimi"


def test_api_compare_returns_correct_differences(client):
    # Arrange: piłkarz 1 to Lewandowski (50, 40, 8), piłkarz 2 to Messi (45, 30, 20)
    # Act
    response = client.get("/api/compare?first_id=1&second_id=2")
    data = response.get_json()
    # Assert
    assert response.status_code == 200
    assert data["appearances_difference"] == 5
    assert data["goals_difference"] == 10
    assert data["assists_difference"] == -12


def test_api_compare_same_player_returns_400(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/api/compare?first_id=1&second_id=1")
    # Assert
    assert response.status_code == 400
    assert response.get_json()["error"] == "Wybierz dwóch różnych piłkarzy"


def test_api_compare_unknown_player_returns_404(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/api/compare?first_id=1&second_id=999")
    # Assert
    assert response.status_code == 404
    assert "999" in response.get_json()["error"]