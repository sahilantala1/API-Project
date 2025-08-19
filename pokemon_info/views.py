import requests
from django.shortcuts import render

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

def home(request):
    pokemon_name = request.GET.get("name", "pikachu").lower()  # default: pikachu
    response = requests.get(f"{POKEAPI_URL}{pokemon_name}")

    if response.status_code == 200:
        data = response.json()
        context = {
            "name": data["name"].capitalize(),
            "id": data["id"],
            # Use high-quality image from official artwork
            "image": data["sprites"]["other"]["official-artwork"]["front_default"]
                    or data["sprites"]["other"]["dream_world"]["front_default"],
            "types": [t["type"]["name"] for t in data["types"]],
            "stats": {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
        }
    else:
        context = {"error": "Pokémon not found"}

    return render(request, "index.html", context)
