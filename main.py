"""Wi-Fi Password Punchline Sprint — entry program.

Writes one Wi-Fi password joke to /output/entry.txt. The line is
fixed here so every run writes the same bytes; the harness
provides /output.
"""

from pathlib import Path

# The joke runs on network hierarchy as social verdict: asking for
# the Wi-Fi before saying hello earns the guest network, and that
# one word from her dad settles the boyfriend's status.
ENTRY = (
    "I asked for the Wi-Fi before I said hello at her parents' "
    "house. Her dad smiled and gave me the guest network."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
