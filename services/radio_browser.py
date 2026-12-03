"""Radio Browser API client."""

from typing import Any

import requests


class RadioBrowserService:
    """Client for the Radio Browser API."""

    BASE_URL = "https://de1.api.radio-browser.info/json"

    def get_stations_by_country(
        self, 
        country_code: str,
        limit: int = 100,
    ) -> list[dict[str, Any]]:
        """Fetch stations for a country."""

        url = (
            f"{self.BASE_URL}/stations/bycountrycodeexact/"
            f"{country_code.upper()}"
        )

        response = requests.get(
            url,
            params={
                "hidebroken": "true",
                "limit": limit,
            },
            timeout=10,
        )

        response.raise_for_status()

        stations = response.json()

        return [
            {
                "station_uuid": station.get("stationuuid"),
                "name": station.get("name"),
                "country_code": station.get("countrycode"),
                "category": station.get("tags"),
                "stream_url": station.get("url_resolved"),
                "homepage": station.get("homepage"),
                "favicon": station.get("favicon"),
                "votes": station.get("votes", 0),
                "last_checked": station.get("lastcheckoktime"),
            }
            for station in stations
            if station.get("stationuuid")
        ]

