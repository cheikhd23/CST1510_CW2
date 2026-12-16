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
- Ask questions about earthquake data using an AI assistant.
- Ask follow-up questions using conversation history.

## Tech Stack

| Area | Tools |
| --- | --- |
| Language | Python (tested locally with 3.9.6) |
| Web app | Streamlit |
| Database | SQLite through Python's `sqlite3` module |
| Data processing | pandas and requests |
| Authentication | bcrypt |
| AI assistant | Groq API using GPT-OSS 120B and the OpenAI Python library |
| Testing | pytest |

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

### Setting up Ask AI (Optional)

To use the AI assistant:

1. Create an API key at [Groq Console](https://console.groq.com/keys).
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Replace the placeholder with your own Groq API key.
4. Restart the Streamlit application.

The AI assistant uses the `openai/gpt-oss-120b` model through Groq.
It receives a summary of the earthquake dataset, including statistics
and five sample records, together with the conversation history.

The rest of the application works without an API key.

### Refresh the earthquake data

Run `python fetch_data.py` to fetch a new sample of up to 500 events with a minimum magnitude of 2.5. Then run `python load_data.py` to import it. **Importing the CSV replaces the earthquake records table.** It overwrites edits made in Manage, and the users table is retained.

## Usage

1. **Home.** Register an account, then sign in.
2. **Data.** Search by place or another column, choose a magnitude range, and sort the results. Use the `row_id` shown in the table to identify a record.
3. **Dashboard.** Choose a group and a measure to compare counts, averages, and depth.
4. **Manage.** Add a record, edit a field using its `row_id`, or confirm a deletion.
5. **Ask AI.** Ask questions about earthquake statistics,
continue the conversation with follow-up questions,
or clear the chat history.

![BENEATH sign-in page with registration and an earthquake focal-depth illustration](docs/screenshot-login.jpg)


## Project Structure

| Path | Purpose |
| --- | --- |
| `main.py` | Homepage, registration and login |
| `visuals.py` | Earthquake depth illustration |
| `pages/1_Data.py` | Search, sort and filter earthquake records |
| `pages/2_Dashboard.py` | Statistics, charts and interactive filters |
| `pages/3_Manage.py` | Add, update and delete records |
| `pages/4_Ask_AI.py` | AI assistant and conversation history |
| `app_model/db.py` | SQLite database connection |
| `app_model/schema.py` | Database table creation |
| `app_model/users.py` | Registration, login and password hashing |
| `app_model/records.py` | Database operations and data management |
| `app_model/session.py` | Session management and page protection |
| `app_model/ai.py` | Dataset summary and AI communication |
| `fetch_data.py` | Retrieve and clean USGS earthquake data |
| `load_data.py` | Import earthquake records into SQLite |
| `DATA/raw.csv` | Original sample of 500 earthquake records |
| `docs/` | Application screenshots |
| `tests/test_project.py` | Automated tests |
| `.streamlit/config.toml` | Application theme |
| `.streamlit/secrets.toml.example` | API key configuration example |
| `requirements.txt` | Required Python libraries |
| `requirements-dev.txt` | Development dependencies |

## Run the Tests

From the project folder, run:

```bash
python -m pytest -v
```

The project includes 12 automated tests covering:

- User registration and successful login.
- Incorrect password rejection.
- Duplicate username rejection.
- Password hashing.
- Adding, updating and deleting records.
- Searching for an existing record.
- Invalid database column rejection.
- Dataset summary generation.
- Category counting.
- AI question and response handling.
- Missing API key handling.
- AI conversation history.

The database tests use temporary SQLite databases to protect
the original earthquake records. The AI tests use a simulated
client, allowing them to run without an internet connection or
API credits.

All 12 tests passed during local testing.

### Test Results

The screenshot below shows all 12 automated tests passing
successfully using pytest.

![BENEATH automated testing results showing 12 passed tests](docs/screenshot-tests.png)
## Security

- bcrypt hashes passwords with a salt. SQLite stores the hash.
- Database values are passed as SQL parameters. Dynamic record column names are checked against the table schema.
- Protected pages check Streamlit session state before loading records.
- The local database, legacy user file, and potential secrets files are excluded from Git. The bundled dataset and public USGS endpoint require no key.
- The AI API key is stored privately in `.streamlit/secrets.toml`
  or an environment variable.
- The real secrets file is excluded from Git using `.gitignore`.
- The AI assistant requires authentication and receives a limited
  summary of the earthquake dataset.

## Author

Cheikh Ahmed Tidiane Dione, M01144875. Built for CST1510 at Middlesex University. [GitHub profile](https://github.com/cheikhd23)

## Acknowledgements

- Data from the [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/) and development guidance from the CST1510 lab materials.
- Built with [Streamlit](https://streamlit.io/), [pandas](https://pandas.pydata.org/), [Requests](https://pypi.org/project/requests/), and [bcrypt](https://pypi.org/project/bcrypt/).
- AI functionality was developed using the Week 12 lab materials
  and the Groq API.
- ChatGPT assisted with debugging, refining parts of the implementation,
 improving documentation and organising and the video demonstration.

## Live Application

🌍 [Launch BENEATH](https://beneath-earthquakes.streamlit.app/)

The application is deployed on Streamlit Community Cloud.
Create an account and log in to explore the earthquake
dataset, dashboard, record management and AI assistant.
