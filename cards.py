import json

from pathlib import Path

INKS = ["Amber", "Amethyst", "Emerald", "Ruby", "Sapphire", "Steel"]
DATA_FILE = Path(__file__).parent / "data" / "cards.json"

def load_cards():
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)

    
def filter_by_ink(cards, ink):
    ink = ink.capitalize()
    if ink not in INKS:
        print(f"{ink} is not a valid ink.")
        return []
    
    filtered_cards = []

    for card in cards:
        if card['ink'] == ink:
            filtered_cards.append(card)

    return filtered_cards