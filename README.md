# 🎵 Internet Radio Player

![Last Commit](https://img.shields.io/github/last-commit/reory/Internet_radio_python)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Repo Size](https://img.shields.io/github/repo-size/reory/Internet_radio_python)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-1E90FF?style=for-the-badge)
![VLC](https://img.shields.io/badge/VLC-Media%20Player-FF8800?style=for-the-badge&logo=vlcmediaplayer&logoColor=white)


A modern desktop Internet Radio application built with `Python`, `CustomTkinter`, and `VLC`. The application provides live radio streaming, station discovery, real-time metadata updates, interactive world-map navigation, and a modular architecture designed for future expansion.

---

## 📑 Table of Contents

- [Problem & Solution](#️-the-problem--solution)
- [Features](#-features)
- [Main Window Interface](#️-main-window-interface)
- [Feature Gallery](#-feature-gallery)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#usage)
- [Tech Stack](#️-tech-stack)
- [Testing](#-testing)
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

### 🖥️ Main Window interface
![Main Window](assets/screenshots/main_.window.png)

### 🎵 Feature Gallery
| Now Playing Card | Station List | Search Bar | UI Map
| :--- | :--- | :--- | :--- |
| ![Now Playing](assets/screenshots/now_playing.png) | ![Station List](assets/screenshots/station_list.png) | ![Search Bar](assets/screenshots/search_bar.png) | ![UI Map Country Station](assets/screenshots/ui_with_map.png)

---

## 📁 Project Structure

```plaintext
internet_radio/
├── app.py                 # Main entry point
├── pyproject.toml         # Python dependencies
├── gui/                   # CustomTkinter UI Components
│   ├── main_window.py
│   ├── now_playing.py
│   ├── station_list.py
│   ├── controls.py
│   ├── world_clock.py
│   ├── world_map.py
├── player/                # Media Engine & Data
│   ├── radio_player.py
│   └── stations.py
│   └── stations.json
└── assets/                # Media & Icons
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

- Python 3.12+
- CustomTkinter
- python-vlc
- Pytest
- JSON
- PIL/Pillow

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
- [ ] Favourite stations support
- [ ] Graphic equalizer
- [ ] Stream recording
- [ ] Recently played stations

---

## 📒 Notes
- Version 1.1 Added Interactive Map for station discovery.

---

**Built by Roy Peters** — [Click here for contact info😁](https://www.linkedin.com/in/roy-p-74980b382/)
