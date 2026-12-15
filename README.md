# CST1510 Data Management Application

This application allows users to explore, analyse and manage data
through an interactive Streamlit interface.

It includes secure registration and login, data visualisation,
database management and an AI-powered data assistant.

## Data Source

[Insert your actual dataset source and link here.]

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Fetch the data:

```bash
python fetch_data.py
```

Load the data into the database:

```bash
python load_data.py
```

Start the application:

```bash
streamlit run main.py
```

## Features

- User registration and login
- Secure password hashing using bcrypt
- SQLite database
- Data searching and sorting
- Interactive dashboard
- Adding, editing and deleting records
- AI-powered data assistant
- Automated testing

## AI Setup

Copy `.streamlit/secrets.toml.example` to
`.streamlit/secrets.toml` and enter your API key.

Never upload your real API key to GitHub.

## Project Structure

| File | Purpose |
|---|---|
| fetch_data.py | Retrieves data from the API |
| load_data.py | Loads data into SQLite |
| main.py | Starts the application |
| pages/ | Application pages |
| app_model/ | Database, authentication and AI functions |
| tests/ | Automated tests |
| requirements.txt | Required Python libraries |

## Testing

```bash
python -m pytest
```