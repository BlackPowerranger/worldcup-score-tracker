import sqlite3

def save_matches(matches):
    # Implementation for saving matches to database
    conn = sqlite3.connect("scraper.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS matches (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        match_group TEXT,
                        round TEXT,
                        date TEXT,
                        team1 TEXT,
                        score1 INTEGER,
                        score2 INTEGER,
                        team2 TEXT,
                        UNIQUE(team1, team2, date)
                   )''')
    
    for match in matches:
        score1 = match['score']['ft'][0] if match.get('score') else None
        score2 = match['score']['ft'][1] if match.get('score') else None
        cursor.execute("INSERT  OR IGNORE INTO matches (match_group, round, date, team1, score1, score2, team2) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (match.get('group'), match.get('round'), match.get('date'), match.get('team1'), score1, score2, match.get('team2')))
        if score1 is not None:
            cursor.execute("UPDATE matches SET score1 = ?, score2 = ? WHERE team1 = ? AND team2 = ? AND date = ? AND score1 IS NULL",
                           (score1, score2, match.get('team1'), match.get('team2'), match.get('date')))
               

    conn.commit()
    conn.close()
