"""Tests for the station repository."""

from data.database import initialise_database
from data.repository import StationRepository


def test_database_initialises():
    """Database can be created."""

    initialise_database()

    repo = StationRepository()

    assert repo is not None


def test_station_insert():
    """Station can be inserted."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()

    repo.insert_station(
        {
            "station_uuid": "test",
            "name": "Test FM",
            "country_code": "UK",
            "category": "Test",
            "stream_url": "http://example.com/stream",
            "homepage": None,
            "favicon": None,
            "votes": 0,
            "last_checked": None,
        }
    )

    assert repo.count() == 1


def test_get_all_returns_list():
    """Repository returns a list of stations."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()

    repo.insert_station(
        {
            "station_uuid": "test",
            "name": "Test FM",
            "country_code": "UK",
            "category": "Test",
            "stream_url": "http://example.com/stream",
            "homepage": None,
            "favicon": None,
            "votes": 0,
            "last_checked": None,
        }
    )

    stations = repo.get_all()

    assert isinstance(stations, list)
    assert len(stations) == 1


def test_delete_all_removes_stations():
    """Delete all removes all records."""

    initialise_database()

    repo = StationRepository()

    repo.insert_station(
        {
            "station_uuid": "test",
            "name": "Test FM",
            "country_code": "UK",
            "category": "Test",
            "stream_url": "http://example.com/stream",
            "homepage": None,
            "favicon": None,
            "votes": 0,
            "last_checked": None,
        }
    )

    repo.delete_all()

    assert repo.count() == 0