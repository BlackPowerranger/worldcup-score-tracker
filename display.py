import sqlite3


def get_matches():
    # Implementation for retrieving matches from database
    conn = sqlite3.connect("scraper.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM matches ORDER BY date ASC")
    matches = cursor.fetchall()
    for match in matches:
        group_or_round = match[1] if match[1] is not None else match[2]
        if match[5] is not None:  
            print(f"{group_or_round} ,Date: {match[3]} {match[4]} {match[5]}- {match[6]} {match [7]}")
            if match [5] > match[6]:
                print(f"Winner: {match[4]}\n")
            elif match[5] < match[6]:
                print(f"Winner: {match[7]}\n")
            else:
                print("Match ended in a draw\n")
        
    conn.close()
    return matches
