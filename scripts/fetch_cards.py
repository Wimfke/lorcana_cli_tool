import requests
import json

all_cards = []

response = requests.get("https://api.lorcast.com/v0/sets")
sets = response.json()["results"]

for s in sets:
    set_id = s["id"]
    response = requests.get(f"https://api.lorcast.com/v0/sets/{set_id}/cards")
    cards = response.json()
    all_cards.extend(cards)

with open("lorcana_cli_tool/data/cards.json", "w", encoding="utf-8") as f:
    json.dump(all_cards, f, indent=2, ensure_ascii=False)