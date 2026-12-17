import os

ENTRY = """The 4-50-180 Iced Matcha Latte (one glass)
4g ceremonial matcha, 50g water at 75°C, 180g cold milk, 12g honey, 110g ice.
Sift matcha into a bowl, add 20g water, whisk to a paste. Add the rest; whisk in a fast W 20 seconds, until foamy. Whisk in honey while warm — it won't dissolve in cold milk.
Glass: ice, then milk. Pour matcha slowly over a spoon's back to layer it on top. Stir, drink.
Tip: 75°C, never boiling — hotter turns matcha bitter; 4g to 230g liquid stays vivid, not milky.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
