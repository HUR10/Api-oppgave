#catfact.py
import requests

def run():
    url = "https://catfact.ninja/fact"
    respons = requests.get(url)

    if respons.status_code != 200:
        print("Feil ved henting:", respons.status_code)
        return

    data = respons.json()
    print("Kattefakta:", data["fact"])
