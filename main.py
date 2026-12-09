"""Wi-Fi Password Punchline Sprint — entry program.

Writes one Wi-Fi password joke to /output/entry.txt. The line is
fixed here so every run writes the same bytes; the harness
provides /output.
"""

from pathlib import Path

# The password itself is an anonymous message to the neighbor
# stealing the Wi-Fi: the 8:04 to 8:05 timestamps prove the
# drilling stopped because the message landed, and the denial
# next door closes the loop.
ENTRY = (
    "We set the Wi-Fi password to 'stopthe8amdrilling' at 8:04. "
    "The drilling stopped at 8:05. Next door denies ever being "
    "on it."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
