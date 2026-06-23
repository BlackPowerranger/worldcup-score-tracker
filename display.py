import sqlite3


def get_matches():
    # Implementation for retrieving matches from database
    conn = sqlite3.connect("scraper.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM matches ORDER BY date ASC")
    matches = cursor.fetchall()
    for match in matches:
        if match[4] is not None:  
            print(f"Date: {match[2]}, {match[3]} {match[4]} - {match[5]} {match[6]}")
    conn.close()
    return matches