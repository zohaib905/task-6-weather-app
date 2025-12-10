import requests

BASE_URL = "http://127.0.0.1:8000"

CITY = "Karachi"

def fetch_live_weather():
    url = f"{BASE_URL}/weather/live?city={CITY}"
    response = requests.get(url)
    if response.status_code == 200:
        print("Live Weather Fetched & Saved:")
        print(response.json())
    else:
        print("Error fetching live weather:", response.status_code, response.text)

def get_latest_weather():
    url = f"{BASE_URL}/weather/latest?city={CITY}"
    response = requests.get(url)
    if response.status_code == 200:
        print("\nLatest Weather Record:")
        print(response.json())
    else:
        print("Error getting latest weather:", response.status_code, response.text)

if __name__ == "__main__":
    fetch_live_weather()
    get_latest_weather()
