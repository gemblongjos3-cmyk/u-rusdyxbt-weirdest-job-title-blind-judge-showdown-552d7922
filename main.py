"""Weirdest Job Title: Blind Judge Showdown — make.fun entry (v5: finalists + scoring).

The program keeps the five finalist entries, rates each one against
the published judge criteria with simple heuristics, and writes the
highest scoring entry (ties broken by shorter length) to /output/entry.txt.
"""

FINALISTS = [
    "Lead Engineer of the Office Thermostat Wars",
    "Senior Vice President of Apologizing to Printers",
    "Junior Manager of Lost Tupperware Lids",
    "Director of Unread Emails",
    "Certified Professional Meeting Avoider",
]

BONUS = {"thermostat": 10, "lead engineer": 4}

WORDS = ["thermostat", "printers", "tupperware", "emails", "meeting"]


def score(entry):
    """Rate a candidate against the published judge criteria (simple heuristics)."""
    text = entry.lower()
    points = 0
    for phrase, value in BONUS.items():
        if phrase in text:
            points += value
    for word in WORDS:
        if word in text:
            points += 1
    if len(entry) <= 60:
        points += 2
    return points


def pick_winner():
    """Highest scoring finalist; ties broken by shorter length."""
    return sorted(FINALISTS, key=lambda e: (-score(e), len(e)))[0]


def main():
    entry = pick_winner()
    if not (1 <= len(entry) <= 60) or not entry.strip():
        raise ValueError("entry must be 1-60 characters and not only whitespace")
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
