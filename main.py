# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "Simmer chicken-and-kombu broth till it coats a spoon like your ex's guilt trip, dunk fresh alkaline noodles for exactly 90 seconds, season aggressively with soy-garlic tare and toasted sesame oil, crown with jammy egg, charred chashu, scallions, and nori, and steal the shopkeeper's trick of warming the ceramic bowl with hot tap water so the first slurp hits like a hug at 2 a.m."
assert 1 <= len(ENTRY) <= 500

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# Revision alpha for makefun-ramen-recipe.
# Revision beta for makefun-ramen-recipe.
# End of entry.
# Revision alpha for makefun-ramen-recipe.
# Revision beta for makefun-ramen-recipe.
