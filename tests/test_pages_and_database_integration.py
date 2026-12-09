"""
test_pages_and_database_integration.py
Testy integracyjne strony HTML oraz bazy danych z repozytorium.
Wszystkie używają tymczasowej bazy, więc nie ruszają football.db.
"""

import sqlite3

import pytest

from app import create_app
from app.database import init_database
from app.repository import PlayerRepository


@pytest.fixture
def client(tmp_path):
    # Wspólny Arrange: aplikacja z nową, czystą bazą
    app = create_app(str(tmp_path / "test.db"))
    return app.test_client()


# ---------- Strona HTML ----------

def test_home_page_shows_form_with_title(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/")
    html = response.get_data(as_text=True)
    # Assert
    assert response.status_code == 200
    assert "Porównywarka statystyk piłkarzy" in html


def test_compare_page_shows_table_with_both_players(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/compare?first_id=1&second_id=2")
    html = response.get_data(as_text=True)
    # Assert
    assert response.status_code == 200
    assert "Robert Lewandowski" in html
    assert "Lionel Messi" in html
    assert "W statystyce przeważa" in html


def test_compare_page_same_player_shows_error_message(client):
    # Arrange: client z czystą bazą przygotowuje fixture
    # Act
    response = client.get("/compare?first_id=3&second_id=3")
    html = response.get_data(as_text=True)
    # Assert
    assert "Wybierz dwóch różnych piłkarzy" in html


# ---------- Baza danych i repozytorium ----------

def test_repository_get_by_id_returns_player_from_database(tmp_path):
    # Arrange
    database_path = str(tmp_path / "test.db")
    init_database(database_path)
    repository = PlayerRepository(database_path)
    # Act
    player = repository.get_by_id(1)
    # Assert
    assert player.name == "Robert Lewandowski"
    assert player.goals == 40


def test_repository_get_by_id_returns_none_for_unknown_id(tmp_path):
    # Arrange
    database_path = str(tmp_path / "test.db")
    init_database(database_path)
    repository = PlayerRepository(database_path)
    # Act
    player = repository.get_by_id(999)
    # Assert
    assert player is None


def test_init_database_twice_does_not_duplicate_players(tmp_path):
    # Arrange
    database_path = str(tmp_path / "test.db")
    # Act: dwa razy przygotowuję tę samą bazę
    init_database(database_path)
    init_database(database_path)
    # Assert
    connection = sqlite3.connect(database_path)
    count = connection.execute("SELECT COUNT(*) FROM players").fetchone()[0]
    connection.close()
    assert count == 30