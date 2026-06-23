import requests

def get_data():
    # Fetch data from the World Cup JSON file
    response = requests.get("https://raw.githubusercontent.com/openfootball/worldcup.json/master/2026/worldcup.json")
    if response.status_code == 200:
        print("Success - Data received")
    else:
        print(f"Something went wrong, {response.status_code}")
    data = response.json()
    matches = data["matches"]
    
    return matches