from datetime import datetime

import customtkinter as ctk
import pytz

from data.countries import get_country_name, get_timezone


class WorldClock(ctk.CTkFrame):
    """Display local time for the selected country."""

    def __init__(self, parent):
        """Initialise the world clock widget."""

        super().__init__(parent)
        self.time_label = ctk.CTkLabel(
            self,
            text="--:--",
            font=("Arial", 14, "bold")
        )
        self.time_label.pack(pady=5)

        self.location_label = ctk.CTkLabel(
            self, 
            text="Select a country",
            font=("Arial", 12)
        )
        self.location_label.pack()


    def update_time(self, country_code):
        """Update the displayed local time."""

        timezone_name = get_timezone(
            country_code
        )

        if not timezone_name:
            return

        timezone = pytz.timezone(
            timezone_name
        )

        now = datetime.now(timezone)

        country_name = get_country_name(
            country_code
        )

        self.time_label.configure(
            text=now.strftime("%H:%M")
        )

        self.location_label.configure(
            text=f"Local Time: {country_name}"
        )