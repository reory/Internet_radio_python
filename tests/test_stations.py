"""Tests for station loading."""

from data.database import initialise_database
from data.repository import StationRepository
from player.stations import load_stations


def test_load_station_basic():
    """Stations can be loaded from DuckDB."""

    initialise_database()

    repo = StationRepository()

    repo.delete_all()

    repo.insert_station(
        {
            "station_uuid": "rock-fm",
            "name": "ROCK FM",
            "country_code": "US",
            "category": "ROCK",
            "stream_url": "http://rock.fm/stream",
            "homepage": None,
            "favicon": None,
            "votes": 0,
            "last_checked": None,
        }
    )

    stations = load_stations()

    assert "ROCK FM" in stations

    assert stations["ROCK FM"]["url"] == (
        "http://rock.fm/stream"
    )

    assert stations["ROCK FM"]["category"] == "ROCK"

    assert stations["ROCK FM"]["country"] == "US"