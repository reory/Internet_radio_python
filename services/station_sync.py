"""Synchronise Radio Browser stations into DuckDB."""

from requests.exceptions import RequestException

from data.repository import StationRepository
from services.radio_browser import RadioBrowserService

SUPPORTED_COUNTRIES = [
    "AU",
    "BR",
    "CA",
    "CH",
    "CN",
    "ES",
    "FR",
    "GB",
    "IN",
    "IT",
    "NG",
    "PL",
    "US",
    "ZA",
]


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

    
    def sync_supported_countries(
        self, 
        limit_per_country: int = 10,
    ) -> int:
        """Sync stations for all supported countries."""

        total = 0

        for country_code in SUPPORTED_COUNTRIES:

            try:
                stations = self.radio_browser.get_stations_by_country(
                    country_code=country_code,
                    limit=limit_per_country,
                )
            except RequestException as error:
                print(f"Failed to sync {country_code}: {error}")

                continue

            for station in stations:
                self.repository.insert_station(station)

            total += len(stations)

        return total

