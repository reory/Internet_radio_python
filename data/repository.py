"""Only this file talks to DuckDB not the actual UI."""

from data.database import get_connection


class StationRepository:
    """Station persistence layer."""

    def get_all(self) -> list[dict]:

        conn = get_connection()

        rows = conn.execute("""
            SELECT
                station_uuid,
                name,
                country_code,
                category,
                stream_url,
                homepage,
                favicon,
                votes,
                last_checked
            FROM stations
            ORDER BY name
        """).fetchall()

        conn.close()

        return [
            {
                "station_uuid": row[0],
                "name": row[1],
                "country_code": row[2],
                "category": row[3],
                "stream_url": row[4],
                "homepage": row[5],
                "favicon": row[6],
                "votes": row[7],
                "last_checked": row[8],
            }
            for row in rows
        ]


    def count(self) -> int:
        """Return station count"""

        conn = get_connection()

        result = conn.execute("""
            SELECT COUNT(*)
            FROM stations
        """).fetchone()

        conn.close()

        return result[0]


    def insert_station(self, station: dict) -> None:
        """Insert a station."""

        conn = get_connection()

        conn.execute("""
            INSERT OR REPLACE INTO stations(
                station_uuid,
                name,
                country_code,
                category,
                stream_url,
                homepage,
                favicon,
                votes,
                last_checked
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,(
            station["station_uuid"],
            station["name"],
            station.get("country_code"),
            station.get("category"),
            station.get("stream_url"),
            station.get("homepage"),
            station.get("favicon"),
            station.get("votes"),
            station.get("last_checked"),
        ))

        conn.close()


    def get_by_country(self, country_code: str) -> list[dict]:
        """Return stations for a country."""

        conn = get_connection()

        rows = conn.execute("""
            SELECT
                station_uuid,
                name,
                country_code,
                category,
                stream_url,
                homepage,
                favicon,
                votes,
                last_checked
            FROM stations
            WHERE country_code = ?
            ORDER BY name
        """,
            (country_code,),
        ).fetchall()

        conn.close()

        return [
            {
                "station_uuid": row[0],
                "name": row[1],
                "country_code": row[2],
                "category": row[3],
                "stream_url": row[4],
                "homepage": row[5],
                "favicon": row[6],
                "votes": row[7],
                "last_checked": row[8],
            }
            for row in rows
        ]


    def get_all_as_station_dict(self) -> dict:
        """Return stations in legacy app format."""

        stations = {}

        for station in self.get_all():
            stations[station["name"]] = {
                "station_uuid": station["station_uuid"],
                "url": station["stream_url"],
                "category": station["category"] or "Unknown",
                "country": station["country_code"],
            }

        return stations


    def delete_all(self) -> None:
        """Remove all stations."""

        conn = get_connection()

        conn.execute("""
            DELETE FROM stations
        """)

        conn.close()


    def add_favourite(self, station_uuid: str) -> None:
        """Add a station to favourites."""

        conn = get_connection()

        conn.execute("""
            INSERT OR IGNORE INTO favourites (
                station_uuid
            )
            VALUES (?)
        """,
            (station_uuid,),
        )

        conn.close()


    def remove_favourite(self, station_uuid: str) -> None:
        """Remove a station from favourites."""

        conn = get_connection()

        conn.execute("""
            DELETE FROM favourites
            WHERE station_uuid = ?
        """,
            (station_uuid,),
        )

        conn.close()


    def is_favourite(self, station_uuid: str) -> bool:
        """Return True if station is favourited."""

        conn = get_connection()

        result = conn.execute("""
            SELECT 1
            FROM favourites
            WHERE station_uuid = ?
        """,
            (station_uuid,),
        ).fetchone()

        conn.close()

        return result is not None


    def get_favourites(self) -> list[dict]:
        """Return all favourite stations."""

        conn = get_connection()

        rows = conn.execute("""
            SELECT
                s.station_uuid,
                s.name,
                s.country_code,
                s.category,
                s.stream_url,
                s.homepage,
                s.favicon,
                s.votes,
                s.last_checked
            FROM favourites f
            JOIN stations s
                ON f.station_uuid = s.station_uuid
            ORDER BY s.name
        """).fetchall()

        conn.close()

        return [
            {
                "station_uuid": row[0],
                "name": row[1],
                "country_code": row[2],
                "category": row[3],
                "stream_url": row[4],
                "homepage": row[5],
                "favicon": row[6],
                "votes": row[7],
                "last_checked": row[8],
            }
            for row in rows
        ]