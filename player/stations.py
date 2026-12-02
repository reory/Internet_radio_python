"""Station Loader."""

from data.repository import StationRepository


def load_stations() -> dict:
    """Load stations from DuckDB."""

    repo = StationRepository()

    return repo.get_all_as_station_dict()

