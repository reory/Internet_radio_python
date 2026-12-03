# UI for the scrollable station list using CTkScrollableFrame.

import customtkinter as ctk
from PIL import Image

from data.repository import StationRepository


class StationList(ctk.CTkScrollableFrame):
    """Scrollable list of available stations."""

    def __init__(self, parent, stations, flags, play_callback):
        """Initialise the station list."""

        super().__init__(parent, width=450, height=300)

        self.stations = stations
        self.flags = flags
        self.play_callback = play_callback

        self.rows = {} # Store row widgets.
        
        # Track which stations are currently visible
        self.filtered_stations = list(stations.keys())

        self.repository = StationRepository()

        self.favourite_ids = {
            station["station_uuid"]
            for station in self.repository.get_favourites()
        }

        self.build_list(stations)


    def on_station_click(self, station_data):
        """Show the selected station's country flag on the map."""

        country_code = station_data.get("country_code", "").lower()

        # Get the flag image
        try:
            path = f"assets/icons/{country_code}.png"
            img = Image.open(path)
            ctk_flag = ctk.CTkImage(light_image=img, dark_image=img, size=(20, 15))

            # Display the selected country's flag on the map.
            self.master.world_map.show_flag(country_code, ctk_flag)
        except Exception as e: # noqa: BLE001 - UI callback, missing/corrupt flag assets must not crash the app
            print(f"Could not load flag for {country_code}: {e}")


    def build_list(self, stations):
        """Build station list entries."""

        # Clear exisiting rows
        for row in self.rows.values():
            row.destroy()
        self.rows.clear()

        # Build new rows
        for name, info in stations.items():
            row = self._create_row(name, info)
            self.rows[name] = row


    def toggle_favourite(self, button, station_uuid):
        """Toggle favourite state."""

        if button.cget("text") == "☆":

            self.repository.add_favourite(station_uuid)

            self.favourite_ids.add(
                station_uuid
            )

            button.configure(text="★", text_color="gold")

        else: 
            self.repository.remove_favourite(station_uuid)

            self.favourite_ids.discard(
                station_uuid
            )

            button.configure(text="☆", text_color="white")


    def _create_row(self, station_name, info):
        """Build a row for a station entry."""

        row = ctk.CTkFrame(self)
        row.pack(fill="x", pady=10, padx=20)

        # Flag
        flag_img = self.flags.get(info["country"])
        if flag_img:
            ctk.CTkLabel(row, image=flag_img, text="").pack(side="left", padx=5)

        # Station name + category
        text = station_name
        ctk.CTkLabel(row, text=text).pack(side="left", padx=5)

        # Determine initial favourite state
        is_favourite = (
            info["station_uuid"]
            in self.favourite_ids
        )

        star_text = "★" if is_favourite else "☆"
        star_color = "gold" if is_favourite else "white"

        # Play button
        ctk.CTkButton(
            row,
            text="Play",
            width=60,
            command=lambda: self.play_callback(station_name)
        ).pack(side="right", padx=10)

        # Favourite button
        favourite_button = ctk.CTkButton(
            row,
            text=star_text,
            text_color=star_color,
            width=10,
        )

        favourite_button.configure(
            command=lambda: self.toggle_favourite(
                favourite_button,
                info["station_uuid"],
            )
        )

        favourite_button.pack(
            side="right",
            padx=5,
        )

        return row


    def filter(self, query):
        """A filter query method - instant show and hide of rows."""
        if not isinstance(query, str):
            return

        query = query.lower()
        self.filtered_stations = []

        for name, row in self.rows.items():
            if query in name.lower():
                row.pack(fill="x", pady=10, padx=20)
                self.filtered_stations.append(name)
            else:
                row.pack_forget()

    
    def get_filtered_stations(self):
        """Return the list of currently visible stations """

        return self.filtered_stations