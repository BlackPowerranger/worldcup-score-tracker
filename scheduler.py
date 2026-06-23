import requests
import sqlite3
from fetcher import get_data
from storage import save_matches
from display import get_matches


if __name__ == "__main__":
    matches = get_data()
    save_matches(matches)
    get_matches()
    input("Press Enter to exit...")