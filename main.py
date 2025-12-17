# main.py
import catfact
import pokeapi
import weather_oslo

def meny():
    print("\n--- API Oppgave ---")
    print("1) Catfact")

    print("2) PokeAPI (Pikachu)")
    print("3) OpenWeather (Oslo)")
    print("0) Avslutt")

while True:
    meny()
    valg = input("Velg program: ").strip()

    if valg == "1":
        catfact.run()
    elif valg == "2":
        pokeapi.run()
    elif valg == "3":
        weather_oslo.run()
    elif valg == "0":
        print("Avslutter...")
        break
    else:
        print("Ugyldig valg, prøv igjen.")
