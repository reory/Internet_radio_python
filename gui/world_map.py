import customtkinter as ctk
from PIL import Image

from data.countries import get_map_coordinates


class WorldMap(ctk.CTkFrame):
    """Display an interactive world map."""

    def __init__(self, parent, image_path="assets/map/world_map.png"):
        """Initialise the world map widget."""

        super().__init__(parent)
        
        self.configure(width=750, height=150)

        # Keep the original image for dynamic resizing.
        self.original_img = Image.open(image_path)
        self.map_image = ctk.CTkImage(
            light_image=self.original_img,
            dark_image=self.original_img,
            size=(750, 150)
        )

        self.label = ctk.CTkLabel(self, image=self.map_image, text="")
        self.pack_propagate(False)
        self.label.pack(expand=True, fill="both")

        self.flag_label = ctk.CTkLabel(self.label, text="", fg_color="transparent")
        self.flag_label.place(x=0, y=0)

        # Keep the map image aligned with widget resizing.
        self.label.bind("<Configure>", self._on_resize)

        self.label.bind("<Button-1>", lambda e: print(
            f"Click Percentages -> x: {e.x/self.label.winfo_width():.3f}, y: {e.y/self.label.winfo_height():.3f}"
        ))


    def _on_resize(self, event):
        """Resize the map image to fit the widget."""
        
        # Keep the image in sync with the actual label dimensions
        self.map_image.configure(size=(event.width, event.height))


    def show_flag(self, country, flag_image):
        """Display a country flag on the map."""

        if flag_image is None:
            return

        coordinates = get_map_coordinates(country)

        if coordinates is None:
            return

        relx, rely = coordinates

        self.flag_label.configure(image=flag_image)
        self.flag_label.image = flag_image

        self.flag_label.place(relx=relx, rely=rely, anchor="center")
        self.flag_label.lift()