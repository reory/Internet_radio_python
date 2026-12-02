"""Country metadata used throughout the application."""

from pathlib import Path

ICON_DIR = Path("assets/icons")

COUNTRY_METADATA = {
    "AU": {
        "name": "Australia",
        "timezone": "Australia/Sydney",
        "flag": "aus.png",
        "map_x": 0.965,
        "map_y": 0.782,
    },
    "BR": {
        "name": "Brazil",
        "timezone": "America/Sao_Paulo",
        "flag": "br.png",
        "map_x": 0.258,
        "map_y": 0.720,
    },
    "CA": {
        "name": "Canada",
        "timezone": "America/Toronto",
        "flag": "can.png",
        "map_x": 0.066,
        "map_y": 0.053,
    },
    "CH": {
        "name": "Switzerland",
        "timezone": "Europe/Zurich",
        "flag": "ch.png",
        "map_x": 0.456,
        "map_y": 0.218,
    },
    "CN": {
        "name": "China",
        "timezone": "Asia/Shanghai",
        "flag": "chi.png",
        "map_x": 0.924,
        "map_y": 0.182,
    },
    "ES": {
        "name": "Spain",
        "timezone": "Europe/Madrid",
        "flag": "es.png",
        "map_x": 0.421,
        "map_y": 0.276,
    },
    "FR": {
        "name": "France",
        "timezone": "Europe/Paris",
        "flag": "fr.png",
        "map_x": 0.446,
        "map_y": 0.236,
    },
    "GB": {
        "name": "United Kingdom",
        "timezone": "Europe/London",
        "flag": "uk.png",
        "map_x": 0.439,
        "map_y": 0.151,
    },
    "IN": {
        "name": "India",
        "timezone": "Asia/Kolkata",
        "flag": "ind.png",
        "map_x": 0.750,
        "map_y": 0.444,
    },
    "IT": {
        "name": "Italy",
        "timezone": "Europe/Rome",
        "flag": "it.png",
        "map_x": 0.494,
        "map_y": 0.253,
    },
    "NG": {
        "name": "Nigeria",
        "timezone": "Africa/Lagos",
        "flag": "ngr.png",
        "map_x": 0.450,
        "map_y": 0.524,
    },
    "PL": {
        "name": "Poland",
        "timezone": "Europe/Warsaw",
        "flag": "pl.png",
        "map_x": 0.483,
        "map_y": 0.204,
    },
    "US": {
        "name": "United States",
        "timezone": "America/New_York",
        "flag": "us.png",
        "map_x": 0.074,
        "map_y": 0.227,
    },
    "ZA": {
        "name": "South Africa",
        "timezone": "Africa/Johannesburg",
        "flag": "sa.png",
        "map_x": 0.527,
        "map_y": 0.796,
    },
}


def get_country_metadata(country_code: str) -> dict:
    """Return metadata for a country."""

    return COUNTRY_METADATA.get(
        country_code.upper(),
        {},
    )


def get_country_name(country_code: str) -> str | None:
    """Return country name."""

    metadata = get_country_metadata(country_code)

    return metadata.get("name")


def get_timezone(country_code: str) -> str | None:
    """Return country timezone."""

    metadata = get_country_metadata(country_code)

    return metadata.get("timezone")


def get_flag_filename(country_code: str) -> str | None:
    """Return flag filename."""

    metadata = get_country_metadata(country_code)

    return metadata.get("flag")


def get_flag_path(country_code: str) -> Path | None:
    """Return full path to flag image."""

    flag = get_flag_filename(country_code)

    if not flag:
        return None

    return ICON_DIR / flag


def get_map_coordinates(country_code: str,) -> tuple[float, float] | None:
    """Return map coordinates."""

    metadata = get_country_metadata(country_code)

    if not metadata:
        return None

    return (
        metadata["map_x"],
        metadata["map_y"],
    )