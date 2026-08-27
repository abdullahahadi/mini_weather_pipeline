# mini-weather-pipeline

A simple Python app that fetches temperature data from Open-Meteo API and stores it in SQLite.

## What it does

- Fetches 7 days of past and future temperature data for Berlin
- Stores data in a SQLite database
- Shows highest and lowest temperatures for each period

## How to run


## Install dependencies
```
pip install requests
```
## Run the app
```
python main.py
```


## Project structure
```
mini-weather-pipeline/
├── main.py           # Runs the pipeline
├── temperatureDB.py  # Database operations
└── temperature.db    # SQLite database (created when you run it)
```
## Example output
```
 Last 7 Days:
📍 Area: Europe/Berlin
🌡️  Highest Temperature: 24.5°C
🌡️  Lowest Temperature:  15.2°C

 Future 7 Days:
📍 Area: Europe/Berlin
🌡️  Highest Temperature: 27.8°C
🌡️  Lowest Temperature:  18.3°C
```
## Database schema
```
CREATE TABLE temperatures (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    timezone TEXT NOT NULL,
    date TEXT NOT NULL,
    temperature FLOAT
);
```
## Technologies
- Python 3
- SQLite
- Open-Meteo API
- Requests library

## License
### MIT

## Files
- main.py - Main application
- temperatureDB.py - Database class
- temperature.db - SQLite database (auto-created)

## Output
Shows highest and lowest temperatures for the last 7 days and next 7 days.