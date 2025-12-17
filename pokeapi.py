# pokeapi.py
import requests

def run():
    url = "https://pokeapi.co/api/v2/pokemon/pikachu"
    respons = requests.get(url)

    if respons.status_code != 200:
        print("Feil ved henting:", respons.status_code)
        return

    data = respons.json()
    hoyde = data["height"]
    vekt = data["weight"]

    print("Pikachu høyde:", hoyde)
    print("Pikachu vekt:", vekt)

