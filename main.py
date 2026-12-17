import os

ENTRY = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 150g cold whole milk, 10g sugar, 100g ice.
1. Sift matcha into a bowl. Whisk with 20g water at 75°C to a smooth paste.
2. Add remaining 40g water and sugar; whisk briskly 20 seconds until foamy and sugar dissolves.
3. Put ice and milk in a glass. Pour matcha slowly over ice to layer; stir before drinking.
Tip: Use 75°C water, never boiling — it keeps ceremonial matcha sweet, not bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
