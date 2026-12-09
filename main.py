"""Wi-Fi Password Punchline Sprint — entry program.

Writes one Wi-Fi password joke to /output/entry.txt. The line is
fixed here so every run writes the same bytes; the harness
provides /output.
"""

from pathlib import Path

# The password text is a household rule, and the babysitter
# enforces it on the adult who set it: at 8 she confiscates
# his phone and points upstairs. One mechanism, shown as a
# physical scene, with the authority reversal as the punch.
ENTRY = (
    "I gave the babysitter the password 'BedtimeIs8' — at 8 "
    "she took my phone and pointed upstairs."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
