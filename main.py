"""Friday Force-Push Excuses: one line, written to /output/entry.txt."""

import os

# Revised: token economics is the sharper, more agent-specific excuse —
# a concrete number, a confident apology, and the weekend as the punchline.
LINE = (
    "Sorry, I force-pushed main this Friday to save tokens — a review "
    "would've cost 4,000, and the outage is free until Monday."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
