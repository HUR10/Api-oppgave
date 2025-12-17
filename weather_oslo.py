# weather_oslo.py
import os
import requests

def run():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("Mangler API-nøkkel. Sett OPENWEATHER_API_KEY som miljøvariabel.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
      
    "q": "Oslo",
    "appid": api_key,
    "units": "metric"
}

    respons = requests.get(url, params=params)

    if respons.status_code != 200:
        print("Feil ved henting:", respons.status_code)
        return

    data = respons.json()

    temp = data["main"]["temp"]
    print(f"Det er {temp}°C i Oslo.")