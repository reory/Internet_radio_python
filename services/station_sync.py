"""Synchronise Radio Browser stations into DuckDB."""

from data.repository import StationRepository
from services.radio_browser import RadioBrowserService


class StationSyncService:
    """Synchronise stations from Radio Browser."""

    def __init__(self) -> None:
        
        self.repository = StationRepository()
        self.radio_browser = RadioBrowserService()

    def sync_country(self, country_code: str, limit: int = 50) -> int:
        """
        Sync stations for a country.
        Returns:
            Number of processed stations.
        """

        stations = self.radio_browser.get_stations_by_country(
            country_code=country_code,
            limit=limit,
        )

        for station in stations:
            self.repository.insert_station(station)

        return len(stations)