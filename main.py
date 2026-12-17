import os

RECIPE = """Velvet Espresso Room Scent
You need: 500 ml water; 18 g coffee beans, lightly cracked; 1 vanilla pod (3 g), split; 6 g dark brown sugar; 2 g cocoa; 5 g orange peel (no pith); 1 cardamom pod, cracked; 0.5 g salt.
1. Put all in a small pan; warm on lowest heat about 5 minutes until tiny bubbles rise. Never boil.
2. Simmer uncovered 20 minutes, adding 100 ml hot water if below half.
3. Rest 10 minutes, then set the warm pan in the room up to 2 hours. Rewarm once, 10 minutes, same day; discard after 24 hours. Crack beans just before use so coffee stays round, not bitter.
Scent: deep espresso softened by creamy vanilla and cocoa, lifted by orange and cardamom - the first minute in a quiet luxury cafe.
Room scent only: never on skin, never drink. Never leave simmering unattended; keep from children and pets; ventilate if strong.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(len(RECIPE))
