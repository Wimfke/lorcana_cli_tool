from cards import load_cards, filter_by_ink

cards = load_cards()
filtered = filter_by_ink(cards, "ruby")

for k, v in filtered[1].items():
    print(f"{k}: {v}")