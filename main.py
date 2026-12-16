"""Soup rescue: dilute first, season last."""

RESCUE_STEPS = (
    "1. Stop simmering; ladle half the soup into a bowl and set it aside.",
    "2. To the pot add 500 ml unsalted water or stock and 300 g chopped unsalted potato, carrot, or rinsed canned beans.",
    "3. Simmer 12-15 minutes until tender, then stir the reserved soup back a ladle at a time, tasting; stop before it turns salty again. Freeze leftover reserved soup.",
    "4. Finish with 1-2 teaspoons lemon juice or vinegar; serve over plain unsalted rice if still assertive.",
    "Why it works: dilution and unsalted bulk spread the same salt through more food; acid brightens flavor without removing salt.",
)


def taste_before_serving(steps):
    text = "\n".join(steps)
    words = len(text.split())
    assert words <= 120, words
    assert "500 ml" in text and "12-15 minutes" in text
    assert "http" not in text.lower()
    if "unsalted" not in text:
        raise ValueError("dilution liquid must be unsalted")
    return text


def serve():
    recipe = taste_before_serving(RESCUE_STEPS)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as pot:
            pot.write(recipe)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as pot:
            pot.write(recipe)


if __name__ == "__main__":
    serve()
