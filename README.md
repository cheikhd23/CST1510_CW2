# BENEATH Earthquake Explorer

A Streamlit app for exploring, comparing, and managing earthquake records from the US Geological Survey.

![BENEATH Dashboard showing earthquake counts and average magnitude by magnitude type](docs/screenshot-dashboard.jpg)

## About

BENEATH helps students and other users explore a sample of recorded earthquakes by place, magnitude, and depth. The included CSV contains 500 earthquake records fetched from the [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/).

## Features

- Register and sign in with a local account.
- Search, sort, and filter records by magnitude in Data Explorer.
- Compare earthquake counts, averages, and the deepest event in the current Dashboard selection.
- Add, update, and delete individual records in Manage.
- Use the bundled dataset or fetch a new sample from USGS through the `EarthquakeSource` class.

## Tech Stack

| Area | Tools |
| --- | --- |
| Language | Python (tested locally with 3.9.6) |
| Web app | Streamlit |
| Database | SQLite through Python's `sqlite3` module |
| Data processing | pandas and requests |
| Authentication | bcrypt |
| Tests | pytest and Streamlit AppTest |

## Getting Started

You need Git and Python 3.9 or later. The local checks used Python 3.9.6.

```bash
git clone https://github.com/cheikhd23/CST1510_CW2.git
cd CST1510_CW2
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python load_data.py
python -m streamlit run main.py
```

On Windows PowerShell, create the environment with `py -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`. Open the local URL printed by Streamlit. The bundled `DATA/raw.csv` works offline and requires no API key.

### Refresh the earthquake data

Run `python fetch_data.py` to fetch a new sample of up to 500 events with a minimum magnitude of 2.5. Then run `python load_data.py` to import it. **Importing the CSV replaces the earthquake records table.** It overwrites edits made in Manage, and the users table is retained.

## Usage

1. **Home.** Register an account, then sign in.
2. **Data.** Search by place or another column, choose a magnitude range, and sort the results. Use the `row_id` shown in the table to identify a record.
3. **Dashboard.** Choose a group and a measure to compare counts, averages, and depth.
4. **Manage.** Add a record, edit a field using its `row_id`, or confirm a deletion.

![BENEATH sign-in page with registration and an earthquake focal-depth illustration](docs/screenshot-login.jpg)

## Project Structure

| Path | Purpose |
| --- | --- |
| `main.py`, `visuals.py` | Streamlit sign-in and registration, plus the focal-depth illustration |
| `pages/1_Data.py` | Search, sort, and filter earthquake records |
| `pages/2_Dashboard.py` | Summary metrics, charts, and filters |
| `pages/3_Manage.py` | Add, update, and delete records |
| `app_model/` | Database connection, schema, authentication, record operations, and session helpers |
| `fetch_data.py`, `load_data.py` | Fetch and clean USGS data, then import the CSV into SQLite |
| `DATA/raw.csv` | Bundled earthquake sample |
| `docs/` | Screenshots of the Dashboard and sign-in page |
| `tests/test_beneath.py` | Automated database and Streamlit checks |
| `.streamlit/config.toml` | Streamlit theme settings |
| `requirements.txt`, `requirements-dev.txt` | Dependencies for running the app and its tests |

## Run the Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The tests run offline with temporary SQLite databases. They check credential validation, protection of all three app pages, empty search and filter results, and adding, editing, and deleting a record through Manage.

## Security

- bcrypt hashes passwords with a salt. SQLite stores the hash.
- Database values are passed as SQL parameters. Dynamic record column names are checked against the table schema.
- Protected pages check Streamlit session state before loading records.
- The local database, legacy user file, and potential secrets files are excluded from Git. The bundled dataset and public USGS endpoint require no key.

## Author

Cheikh Ahmed Tidiane Dione, M01144875. Built for CST1510 at Middlesex University. [GitHub profile](https://github.com/cheikhd23)

## Acknowledgements

- Data from the [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/) and development guidance from the CST1510 lab materials.
- Built with [Streamlit](https://streamlit.io/), [pandas](https://pandas.pydata.org/), [Requests](https://pypi.org/project/requests/), and [bcrypt](https://pypi.org/project/bcrypt/).
- ChatGPT assisted with refining parts of the implementation, checking behaviour, writing setup instructions, and preparing automated tests.
