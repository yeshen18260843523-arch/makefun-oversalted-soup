"""Rescue steps for an oversalted soup."""

import os

SOUP_STEPS = [
    "1. Stop seasoning. Ladle out 1-2 cups of salty broth; freeze it for a future unsalted pot.",
    "2. Replace it with the same amount of unsalted water or stock. Simmer 5 minutes, then taste.",
    "3. Stir in 1 cup unsalted cooked rice, beans, pasta, or diced potato. Simmer 10 minutes.",
    "4. Add 1-2 teaspoons lemon juice or vinegar, plus 1 teaspoon sugar only if it tastes sharp. Wait 2 minutes; taste again.",
    "5. Still salty? Dilute with another 1/2 cup water, or serve over unsalted rice or bread.",
    "Why it works: dilution and unsalted bulk lower the salt in each bite; acid brightens flavor but does not remove salt.",
]

ENTRY = "\n".join(SOUP_STEPS)


def taste_check(text: str) -> str:
    words = text.split()
    if len(words) > 110:
        raise ValueError("soup rescue exceeds 110 words")
    if "Why it works:" not in text.splitlines()[-1]:
        raise ValueError("last line must explain why it works")
    numbered = [line for line in text.splitlines() if line[:2] in {"1.", "2.", "3.", "4.", "5."}]
    if len(numbered) != 5:
        raise ValueError("soup rescue needs five numbered steps")
    if "http" in text.lower():
        raise ValueError("soup rescue must not contain links")
    return text


def serve_soup_entry() -> None:
    final = taste_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as pot:
            pot.write(final)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as pot:
            pot.write(final)


if __name__ == "__main__":
    serve_soup_entry()
