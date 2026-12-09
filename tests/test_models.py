"""
test_models.py
Testy jednostkowe modeli: zwycięzca porównania i zamiana piłkarza na słownik.
"""

from app.models import Player, StatsComparison


def make_players():
    first = Player(1, "First Player", "Club A", "Napastnik", 50, 40, 10)
    second = Player(2, "Second Player", "Club B", "Pomocnik", 30, 5, 2)
    return first, second


def test_get_winner_name_returns_first_player_when_he_wins_more_statistics():
    # Arrange: pierwszy wygrywa we wszystkich trzech statystykach
    first, second = make_players()
    comparison = StatsComparison(first, second, 20, 35, 8)
    # Act
    winner = comparison.get_winner_name()
    # Assert
    assert winner == "First Player"


def test_get_winner_name_returns_second_player_when_he_wins_more_statistics():
    # Arrange: drugi wygrywa we wszystkich trzech statystykach
    first, second = make_players()
    comparison = StatsComparison(first, second, -20, -35, -8)
    # Act
    winner = comparison.get_winner_name()
    # Assert
    assert winner == "Second Player"


def test_get_winner_name_returns_none_when_there_is_a_draw():
    # Arrange: każdy wygrywa po jednej statystyce, jedna jest równa
    first, second = make_players()
    comparison = StatsComparison(first, second, 5, -5, 0)
    # Act
    winner = comparison.get_winner_name()
    # Assert
    assert winner is None


def test_player_to_dict_returns_all_fields():
    # Arrange
    first, _ = make_players()
    # Act
    result = first.to_dict()
    # Assert
    assert result == {
        "id": 1,
        "name": "First Player",
        "club": "Club A",
        "position": "Napastnik",
        "appearances": 50,
        "goals": 40,
        "assists": 10,
    }