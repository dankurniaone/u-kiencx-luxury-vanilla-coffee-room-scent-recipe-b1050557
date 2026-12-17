import os

RECIPE = """Velvet Espresso Simmer Pot

Need: 750 ml water, 30 g coarse coffee (4 tbsp), 2 tsp vanilla extract, 1 tbsp brown sugar, 1 tsp cocoa, 1 cinnamon stick, 5 cm orange peel (no pith), 2 cracked cardamom pods, pinch of salt.

1. Put all but vanilla in a small pan. Warm on low until tiny bubbles rise, about 5 minutes. Never boil.
2. Lid ajar, simmer lowest heat 25 minutes. Add 100 ml hot water if it falls by a third.
3. Off heat, stir in vanilla, simmer 10 minutes more. Late vanilla stays soft, not cooked away.
4. Let steam drift, never unattended. Scents one room 2 hours. Refrigerate, re-simmer once next day, discard.

Dark rounded coffee under warm-cream vanilla, orange and cardamom lifting the edges: a quiet hotel lounge, not a spilled latte. Room only; do not drink or apply to skin.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(RECIPE)
print(len(RECIPE), "characters")
