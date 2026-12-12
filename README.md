# BENEATH Earthquake Explorer

BENEATH is a Streamlit app for exploring a sample of earthquake records from
the US Geological Survey (USGS). Registered users can search and filter the
catalogue, compare summary statistics, and add, edit or delete records.

## Run from a fresh clone

In a terminal, open the cloned `CST1510_CW2` folder. Use Python 3.9 or later.
The dependencies and commands below were tested with Python 3.9.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python load_data.py
python -m streamlit run main.py
```

On Windows PowerShell, activate the virtual environment with
`.venv\Scripts\Activate.ps1` instead. Open the local URL printed by Streamlit.
Register a local account, log in, and use the sidebar to open Data, Dashboard,
or Manage. The bundled `DATA/raw.csv` provides the initial records. It requires
no download or API key to run the app with that dataset.

### Refresh the dataset

Run `python fetch_data.py` to request a new snapshot from the
[USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/).
The request asks for up to 500 events with a minimum magnitude of 2.5.
Run `python load_data.py` to import the new snapshot. Importing the CSV
**replaces the earthquake records table**, so it overwrites record changes
made in Manage. The users table remains in the local database.

## Project structure

| Path | Purpose |
| --- | --- |
| `fetch_data.py` | Fetches USGS data, flattens and cleans it, then writes the CSV. |
| `load_data.py` | Sets up and loads the local SQLite database. |
| `main.py` | Streamlit entry point with registration, login and logout. |
| `pages/` | Data Explorer, Dashboard and Manage. |
| `app_model/` | Database connection, schema, user accounts, records and session helpers. |
| `visuals.py` | Focal-depth illustration used on the sign-in page. |
| `DATA/raw.csv` | Bundled earthquake snapshot. |
| `tests/` | pytest checks for the database and Streamlit pages. |

## Run the tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Tests build a temporary SQLite database from the bundled CSV. They cover
credential validation, protected pages, record changes, and filter results.
They run offline and leave the working database untouched.

## Local data

The SQLite database is created at `DATA/app.db`. User passwords are stored
as bcrypt hashes. The local database, any legacy `DATA/users.txt`, and local
secrets files are excluded from Git.
