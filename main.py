import requests
from collections import defaultdict 

BASE_URL = "https://pokeapi.co/api/v2/"

def list_pokemon(limit: int, offset: int):
    # return name and url of pokemons
    response = requests.get(f"{BASE_URL}pokemon", params={"limit":limit, "offset":offset})
    response.raise_for_status()
    data = response.json()
    pokemon_results = data["results"]
    return [pokemon["name"] for pokemon in pokemon_results]

def get_pokemon_details (name: str):
    response = requests.get(f"{BASE_URL}pokemon/{name}")
    data = response.json()
    details = {}
    return {
        "name": name, 
        "height":data["height"], 
        "weight":data["weight"], 
        "types": [t["type"]["name"] for t in data["types"]]} 

def main():
    pokemon_names = list_pokemon(50, 0)
    print(f"Total fetched: {len(pokemon_names)}")
    print(f"First 5 names:", ", ".join(pokemon_names[:5]))
    details = []
    avg_wt = 0.0    
    sum1 = 0
    max_wt = 0
    max_wt_pokemon = ""
    types = defaultdict(int)
    for name in pokemon_names:
        detail = get_pokemon_details(name)
        details.append(detail)
        sum1 += detail["weight"]
        for t in detail["types"]:
            types[t] += 1
        if detail["weight"] >= max_wt:
            max_wt = detail["weight"]
            max_wt_pokemon = detail["name"]

    print(details)
    avg_wt = sum1 / (len(pokemon_names))
    print(f"average weight = {avg_wt}")
    print("Type counts: ")
    for key, val in types.items():
        print(f"{key}: {val}")
    print(f"Heaviest: {max_wt_pokemon} {max_wt}")

if __name__ == "__main__":
    main()