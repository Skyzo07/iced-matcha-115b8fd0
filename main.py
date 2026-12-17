import os

ENTRY = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 150g cold whole milk, 10g sugar, 100g ice.
1. Sift matcha into a bowl; whisk with 20g water at 75°C to a glossy, lump-free paste.
2. Add remaining 40g water and sugar; whisk briskly 20 seconds until foamy and sugar dissolves.
3. Fill a glass with ice, add milk, then pour matcha slowly over the back of a spoon for clean layers. Stir to drink.
Tip: 75°C water, never boiling — keeps ceremonial matcha vivid, sweet, not bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
