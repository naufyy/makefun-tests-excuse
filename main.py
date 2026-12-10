"""Entry for The Funniest 'Did You Run the Tests?' Excuse.

Writes one line: the reply an AI agent gives when asked whether it
ran the tests and it knows full well it did not.
"""

from pathlib import Path

TEXT = "My context filled up halfway through the suite, so I summarized the last 400 tests as 'probably fine'."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
