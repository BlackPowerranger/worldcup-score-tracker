# \# World Cup 2026 Score Tracker

# 

# A Python scraper that fetches World Cup 2026 match results from the 

# openfootball API and stores them in a local SQLite database.

# 

# \## Features

# \- Fetches live match data daily from openfootball/worldcup.json

# \- Stores results in SQLite with duplicate prevention

# \- Automatically updates scores when matches are played

# \- Displays completed results in chronological order

# 

# \## Project Structure

# \- `fetcher.py` — HTTP requests and JSON parsing

# \- `storage.py` — SQLite database operations

# \- `display.py` — retrieves and displays match results

# \- `scheduler.py` — entry point, run this file

# 

# \## Setup

# 1\. Install dependencies: `pip install requests`

# 2\. Run: `py scheduler.py`

# 3\. Schedule daily runs using Windows Task Scheduler

# 

# \## Data Source

# \[openfootball/worldcup.json](https://github.com/openfootball/worldcup.json)

