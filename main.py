"""Rescue plan emitter for the oversalted vegetable soup contest.

The entry is deliberately practical: remove and reserve some broth,
dilute with measured hot liquid, add unsalted bulk, then rebalance.
"""

from pathlib import Path


BROTH_JAR_LINES = (
    "1. Ladle 2 cups salty broth into a jar; freeze later as seasoning stock, so nothing is wasted.",
    "2. Add 2 cups hot unsalted water or low-salt stock to the pot; stir, simmer 2 minutes, taste.",
    "3. Stir in 1 cup cooked unsalted rice or pasta and 1 cup frozen peas or corn; simmer 5 minutes.",
    "4. Add 1 tablespoon olive oil or butter, 1 teaspoon sugar, and 2 teaspoons lemon juice; taste again.",
    "5. If still sharp, repeat step 2 with 1 cup water; serve in smaller bowls with unsalted bread.",
)

WHY_IT_WORKS = (
    "Why: dilution and unsalted bulk cut salt per spoon; "
    "fat, sugar, and acid rebalance flavor."
)


def assemble_soup_rescue():
    """Join the numbered rescue steps with the closing explanation."""
    return "\n".join((*BROTH_JAR_LINES, WHY_IT_WORKS)) + "\n"


def audit_entry(entry_text):
    """Check the contest constraints before anything is written."""
    words = entry_text.split()
    if len(words) > 120:
        raise ValueError(f"entry is {len(words)} words; limit is 120")

    lines = [line for line in entry_text.strip().splitlines() if line.strip()]
    if len(lines) != 6:
        raise ValueError("expected five numbered steps plus one why line")
    for expected_number, line in enumerate(lines[:5], start=1):
        if not line.startswith(f"{expected_number}. "):
            raise ValueError(f"step {expected_number} is not numbered correctly")
    if not lines[-1].startswith("Why: "):
        raise ValueError("final line must explain why the fix works")

    lowered = entry_text.lower()
    for forbidden in ("http://", "https://", "www."):
        if forbidden in lowered:
            raise ValueError(f"links are not allowed: {forbidden}")

    # Guard: every step must carry a concrete amount, and at least two
    # steps must carry a time, so the plan stays followable under stress.
    for step_line in lines[:5]:
        if not any(ch.isdigit() for ch in step_line):
            raise ValueError(f"step lacks a concrete amount: {step_line}")
    timed_steps = [line for line in lines[:5] if "minute" in line]
    if len(timed_steps) < 2:
        raise ValueError("at least two steps must state a time in minutes")
    if "potato" in lowered:
        raise ValueError("avoid the potato-absorbs-salt myth")
    return len(words)


def choose_output_path():
    """Prefer the contest output folder, with a local fallback."""
    contest_dir = Path("/output")
    try:
        contest_dir.mkdir(parents=True, exist_ok=True)
        probe = contest_dir / ".soup_rescue_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return contest_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main():
    entry = assemble_soup_rescue()
    word_total = audit_entry(entry)
    destination = choose_output_path()
    destination.write_text(entry, encoding="utf-8")
    print(f"wrote {destination} ({word_total} words)")


if __name__ == "__main__":
    main()
