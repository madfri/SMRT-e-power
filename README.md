# SMRT e-Power HV Dashboard ⚡

A Streamlit-based dashboard for viewing SMRT North-South & East-West Line (NSEWL) high-voltage (HV) and low-voltage (LV) power system diagrams.

## Overview

This application provides engineers and operations staff with a centralized, searchable interface for accessing electrical diagrams across the SMRT NSEWL network, including:

- **22 kV system diagrams** – High-voltage supply schematics
- **415 V AC system diagrams** – Low-voltage distribution schematics
- **Station layout diagrams** – Physical equipment layouts
- **Network overview** – Full power supply network map

## Features

| View Mode | Description |
|-----------|-------------|
| **Station Diagrams** | Select any station by line (NSL, EWL, Interchange, Depot/Other) and browse its 22 kV, 415 V, and layout diagrams in tabs. |
| **Network Overview** | Displays the full network map and all 22 kV section diagrams across the system. |
| **All 22 kV Diagrams** | Paginated gallery of every 22 kV diagram. |
| **All 415 V Diagrams** | Paginated gallery of every 415 V diagram. |
| **All Layouts** | Paginated gallery of every layout diagram. |
| **Search by Menu** | Directly jump to a diagram by its menu number (e.g. `12`, `96`, `304`). |

## Project Structure

```
.
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── page_mapping.json       # Diagram metadata keyed by menu number
├── station_mapping.json    # Station-to-diagram mapping
└── assets/
    ├── diagrams/           # Diagram images (menu{num}.png)
    ├── audio/              # Audio assets
    └── buttons/            # Button assets
```

## Setup

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**

   ```bash
   streamlit run app.py
   ```

The dashboard will open at `http://localhost:8501` by default.

## Data Files

- **`page_mapping.json`** – Maps each menu number to its label, diagram type (`22kV`, `415V`, `Layout`, etc.), and associated stations.
- **`station_mapping.json`** – Maps each station code to the list of diagram pages (menu numbers) that belong to it.

Diagram image files should be placed in `assets/diagrams/` and named `menu{number}.png` (e.g. `menu12.png`).

## Supported Stations

The app recognizes station codes across the NSEWL network, including:

- **North-South Line (NSL):** Admiralty, Yishun, Bishan, Orchard, Dhoby Ghaut, Marina Bay, etc.
- **East-West Line (EWL):** Boon Lay, Jurong East, Clementi, Buona Vista, Outram Park, Paya Lebar, Changi Airport, etc.
- **Depots / Others:** Tuas Depot, Tuas Workshop, etc.

## Requirements

- Python 3.8+
- [Streamlit](https://streamlit.io/) >= 1.28.0
- [Pillow](https://python-pillow.org/) >= 10.0.0

## License

Internal use – SMRT Corporation Ltd.
