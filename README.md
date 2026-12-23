# Smart Crime System

## Overview

Smart Crime System is a lightweight Streamlit-based dashboard for visualizing crime data, generating heatmaps, showing simple trend predictions, recommending patrol order, and ranking areas by risk. The project uses a CSV dataset (`crime_dataset_india.csv`) and modular Python components to provide an interactive analytics interface.

## Key Features

- Crime Heatmap: Geographic heatmap of crime intensity using Folium.
- Time-based Prediction Graph: Yearly crime trend visualization for selected cities.
- Patrol Route Suggestion: Simple graph-based patrol ordering based on city crime counts.
- Risk Ranking: Tabular ranking of cities by crime count.
- Authentication: Minimal login gate to access dashboard pages.

## Architecture

The project is organized as a small Streamlit app with modular pages. High-level components:

- `app.py`: Main Streamlit entrypoint. Manages session state, login gating, and sidebar navigation.
- `login.py`: Simple login UI that sets `st.session_state["logged_in"]` on successful authentication.
- `heatmap.py`: Loads the dataset, maps city names to coordinates, and renders a Folium heatmap via `streamlit_folium`.
- `prediction.py`: Loads the dataset and plots yearly crime trends for a selected city using Matplotlib.
- `patrol.py`: Builds a simple NetworkX graph from top cities and produces a DFS-based patrol order.
- `ranking.py`: Computes and displays city-level crime counts in a table.
- `utils.py`: Placeholder for shared helper functions (currently empty).
- `crime_dataset_india.csv`: Source dataset containing crime incident records used by all modules.

All modules are imported by `app.py` and invoked from the sidebar navigation.

## Data Flow

1. On start, `app.py` checks `st.session_state["logged_in"]`. If not logged in, it calls `login()` from `login.py`.
2. After login, the sidebar sends the user to one of the pages: Dashboard, Crime Heatmap, Prediction Graph, Patrol Route, or Risk Ranking.
3. Pages load `crime_dataset_india.csv` directly with `pandas.read_csv` and process data locally (no external DB).
   - `heatmap.py` maps `City` to lat/long and builds a heatmap.
   - `prediction.py` parses `Date Reported` into year and plots counts per year for a selected city.
   - `patrol.py` extracts the top cities by incident count and produces a simple route using NetworkX.
   - `ranking.py` produces a city-wise count table.

## File Descriptions

- `app.py` — main application, controls navigation and session state.
- `login.py` — login page (default admin credentials: `admin@crime.com` / `admin123`).
- `heatmap.py` — folium heatmap page; contains a city -> lat-lon mapping for a set of major cities.
- `prediction.py` — yearly trend chart using Matplotlib.
- `patrol.py` — patrol route suggestion using NetworkX and city counts.
- `ranking.py` — area risk ranking table using Pandas.
- `utils.py` — empty currently; use for helpers and shared utilities.
- `crime_dataset_india.csv` — dataset source used across pages.

## Setup & Run

1. Create a virtual environment and install dependencies from `requirements.txt`:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run the Streamlit app:

```bash
streamlit run app.py
```

3. Open the browser URL printed by Streamlit (usually `http://localhost:8501`).

## Notes & Limitations

- Authentication is placeholder-level only; replace with a secure auth flow for production.
- Geolocation mapping in `heatmap.py` is a manual city-to-coordinate dictionary and should be replaced with precise lat/lon per incident in the dataset for accurate maps.
- Prediction is currently a simple trend plot (counts by year). Replace with modeling code (e.g., time-series forecasting or ML models) for true predictions.
- `utils.py` can be used to centralize dataset loading, caching (`st.cache_data`), and common transforms.

## Recommended Enhancements

- Add caching and error handling for CSV loads.
- Use a database or Parquet files for larger datasets.
- Improve patrol routing to use real coordinates and route optimization (TSP / VRP solvers).
- Add unit tests for data transforms and small integration tests for pages.

## Contact

For questions or help extending the project, open an issue or contact the maintainer.

## Running the Django version

After installing dependencies (see `requirements.txt`), run the standard Django commands to prepare the project:

```bash
python manage.py migrate
python manage.py createsuperuser  # or use the management command below
python manage.py runserver
```

You can also create the default superuser included with the project by running:

```bash
python manage.py create_default_superuser
```

---
Generated from the repository layout and source files.
