"""
test_comparison_service.py
Testy jednostkowe serwisu porównywania.
Zamiast prawdziwej bazy używam FakeRepository, czyli prostej klasy z listą piłkarzy.
Dzięki temu testuję tylko logikę (sprawdzanie wyboru i odejmowanie).
"""

import pytest

from app.comparison_service import ComparisonService
from app.exceptions import InvalidSelectionError, PlayerNotFoundError
from app.models import Player


class FakeRepository:
    """Atrapa repozytorium: trzyma piłkarzy w liście, bez bazy danych."""

    def __init__(self, players):
        self.players = players

    def get_by_id(self, player_id):
        for player in self.players:
            if player.id == player_id:
                return player
        return None


def make_service():
    # id, imię, klub, pozycja, występy, gole, asysty
    strong = Player(1, "Strong Player", "Club A", "Napastnik", 50, 40, 10)
    weak = Player(2, "Weak Player", "Club B", "Pomocnik", 30, 5, 2)
    return ComparisonService(FakeRepository([strong, weak]))


def test_compare_returns_correct_appearances_difference():
    # Arrange
    service = make_service()
    # Act
    result = service.compare(1, 2)
    # Assert
    assert result.appearances_difference == 20


def test_compare_returns_correct_goals_difference():
    # Arrange
    service = make_service()
    # Act
    result = service.compare(1, 2)
    # Assert
    assert result.goals_difference == 35


def test_compare_returns_correct_assists_difference():
    # Arrange
    service = make_service()
    # Act
    result = service.compare(1, 2)
    # Assert
    assert result.assists_difference == 8


def test_compare_returns_negative_difference_when_first_player_is_weaker():
    # Arrange
    service = make_service()
    # Act (kolejność odwrócona: słabszy jest pierwszy)
    result = service.compare(2, 1)
    # Assert
    assert result.goals_difference == -35


def test_compare_same_player_raises_invalid_selection_error():
    # Arrange
    service = make_service()
    # Act
    with pytest.raises(InvalidSelectionError) as error:
        service.compare(1, 1)
    # Assert
    assert str(error.value) == "Wybierz dwóch różnych piłkarzy"


def test_compare_missing_player_id_raises_invalid_selection_error():
    # Arrange
    service = make_service()
    # Act
    with pytest.raises(InvalidSelectionError) as error:
        service.compare(None, 2)
    # Assert
    assert str(error.value) == "Wybierz obu piłkarzy"


def test_compare_unknown_player_raises_player_not_found_error():
    # Arrange
    service = make_service()
    # Act
    with pytest.raises(PlayerNotFoundError) as error:
        service.compare(1, 999)
    # Assert
    assert "999" in str(error.value)