from pathlib import Path

NIGHT_SHIFT = [
    "I knocked Mia's tooth off the dresser at 8:14",
    "so the Tooth Fairy could find it;",
    "she left $5, and now I'm on payroll.",
]


def excuse_line():
    # Mia's tooth first, the fairy's $5 second, payroll as the last word.
    return " ".join(piece.strip() for piece in NIGHT_SHIFT)


def write_entry():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
