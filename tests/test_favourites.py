"""Tests for favourite station support."""

from data.database import initialise_database
from data.repository import StationRepository


def create_test_station(repo: StationRepository) -> None:
    """Insert a station for favourite testing."""

    repo.insert_station(
        {
            "station_uuid": "test-station",
            "name": "Test FM",
            "country_code": "GB",
            "category": "Test",
            "stream_url": "http://example.com",
            "homepage": None,
            "favicon": None,
            "votes": 0,
            "last_checked": None,
        }
    )


def test_add_favourite():
    """A station can be added as a favourite."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()
    create_test_station(repo)

    repo.remove_favourite("test-station")

    repo.add_favourite("test-station")

    assert repo.is_favourite("test-station")


def test_remove_favourite():
    """A favourite station can be removed."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()
    create_test_station(repo)

    repo.add_favourite("test-station")

    repo.remove_favourite("test-station")

    assert not repo.is_favourite("test-station")


def test_is_favourite_returns_false():
    """Unknown stations are not favourites."""

    initialise_database()

    repo = StationRepository()

    repo.remove_favourite("missing-station")

    assert not repo.is_favourite("missing-station")


def test_get_favourites_returns_list():
    """Favourite stations can be retrieved."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()
    create_test_station(repo)

    repo.remove_favourite("test-station")
    repo.add_favourite("test-station")

    favourites = repo.get_favourites()

    assert isinstance(favourites, list)
    assert len(favourites) == 1


def test_get_favourites_contains_station():
    """Favourite station data is returned."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()
    create_test_station(repo)

    repo.remove_favourite("test-station")
    repo.add_favourite("test-station")

    favourite = repo.get_favourites()[0]

    assert favourite["station_uuid"] == "test-station"
    assert favourite["name"] == "Test FM"