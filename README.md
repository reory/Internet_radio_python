# 🎵 Internet Radio Player

![Last Commit](https://img.shields.io/github/last-commit/reory/Internet_radio_python)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Repo Size](https://img.shields.io/github/repo-size/reory/Internet_radio_python)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-1E90FF?style=for-the-badge)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=for-the-badge&logo=duckdb&logoColor=000000)
![VLC](https://img.shields.io/badge/VLC-Media%20Player-FF8800?style=for-the-badge&logo=vlcmediaplayer&logoColor=white)


A modern desktop Internet Radio application built with `Python`, `DuckDB` `CustomTkinter`, and `VLC`. The application provides live radio streaming, station discovery, real-time metadata updates, interactive world-map navigation, and a modular architecture designed for future expansion.

---

## 📑 Table of Contents

- [Problem & Solution](#️-the-problem--solution)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Feature Gallery](#-feature-gallery)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#usage)
- [Tech Stack](#️-tech-stack)
- [Testing](#testing)
- [Roadmap Features](#️-roadmap-features)
- [Notes](#-notes)

---

## 🕵🏼‍♀️ The Problem & Solution

### 🕵🏼‍♀️ Problem

Traditional desktop radio applications are often cluttered, outdated, or difficult to navigate. Discovering stations across different countries can require multiple websites and inconsistent user experiences.

### ✅ Solution

Internet Radio Player provides a modern Python desktop application that combines live streaming, station discovery, interactive mapping, and metadata visualisation into a single unified interface.

---

## 🚀 Features

- **Global Radio Streaming**: Listen to stations from multiple countries through a unified interface.
- **Interactive Station Discovery**: Browse and select stations directly from an interactive world map.
- **Live Metadata**: Display currently playing track and artist information when available.
- **Smart Search**: Instantly filter stations by name.
- **Playback Controls**: Integrated volume management and stream controls.
- **Country Visualisation**: View stations alongside geographic context and country identifiers.
- **Modular Architecture**: Separation of UI, player, and data layers for maintainability.

---

## 📸 Screenshots

### Station Browser
- Browse 140+ live radio stations with search, favourites, and one-click playback.
![GUI](assets/screenshots/main_.window.png)

### Now Playing
- Live station playback with real-time track metadata and status updates.
![](assets/screenshots/now_playing.png)

### Smart Search
- Instantly filter and discover stations across multiple countries and genres.
![](assets/screenshots/search_bar.png)

### Station Directory
- Browse live stations with country flags, categories, and one-click playback.
![](assets/screenshots/station_list.png)

### World Map & Timezones
- Track station locations with country flags and local clock support.
![](assets/screenshots/ui_with_map.png)

### Favourite Station Support
- Quickly save and manage favourite stations with persistent star indicators.
![](assets/screenshots/saved%20station%20ui.png)

---

## 📁 Project Structure

```plaintext
internet_radio/
├── app.py                 # Main entry point
├── pyproject.toml         # Python dependencies
|
├── data/                  # Shared application data
|   ├── countries.py       # Flags, maps, timezones
│   ├── database.py        # DuckDB connection
|   └── repository.py      # Data access layer
|
├── gui/                   # CustomTkinter UI Components
│   ├── main_window.py     # Main application window
│   ├── now_playing.py     # Now playing card
│   ├── station_list.py    # Station browser
│   ├── controls.py        # Playback controls
│   ├── world_clock.py     # Country local time
│   ├── world_map.py       # Interactive world map
|
├── player/                # Media Engine & Data
│   ├── radio_player.py    # VLC radio player
│   └── stations.py        # Station loader
|   
├── services/              # External integrations
|   ├── radio_browser.py   # Radio Browser client
│   └── station_sync.py    # API → DuckDB sync
|           
├──  assets/                # Media & Icons
|    └── icons/
|    └── map/
|    └── screenshots/
├── tests/                # Pytest suite
```

---

## 📦 Installation

1. **Clone the repository and install:**
```bash
git clone https://github.com/reory/Internet_radio_python.git
cd Internet_radio_python
```

2. **Install UV:**
```bash
pip install uv
```

3. **Install dependencies:**
```bash
uv sync
```

4. **Activate the virtual environment:**

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

---

> [!IMPORTANT]
> This app requires the VLC media player (64-bit) installed on your system to function.
> **DOWNLOAD VLC here [here](https://www.videolan.org/vlc/)**

---

## Usage

This project requires both the backend and frontend to be running simultaneously.

1. **Run the app:** 

```bash
uv run python app.py
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python 3.12+ | Core application language |
| CustomTkinter | Modern desktop user interface |
| python-vlc | Audio streaming and playback |
| DuckDB | Local station and favourites database |
| Radio Browser API | Live global station directory |
| Requests | API communication |
| Pillow (PIL) | Image and icon processing |
| Pytz | World timezone calculations |
| Pytest | Automated testing framework |

---

## Testing🚦

The project includes a growing Pytest suite covering:

- Station search functionality
- Radio playback logic
- Station list management
- Data validation

Run tests with:

```bash
uv run pytest
```
---

## 🗺️ Roadmap Features

I am currently working on scaling this project. 
Planned features include:

- [x] Added Interactive Map for station discovery.
- [x] Radio Browser API integration
- [x] DuckDB station database
- [x] Favourite stations support
- [ ] Graphic equalizer
- [ ] Stream recording
- [ ] Recently played stations

---

## 📒 Notes
- Version 1.1 Added Interactive Map for station discovery.

---

**Built by Roy Peters** — [Click here for contact info😁](https://www.linkedin.com/in/roy-p-74980b382/)
