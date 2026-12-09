"""The One-Sentence Office Joke-Off — make.fun bounty entry.

Running this program writes a single line to /output/entry.txt.
"""
from pathlib import Path

SENTENCE = 'Our standup is the only meeting where everyone reports being blocked by the same person who scheduled it, and the update is that the update will be updated tomorrow.'


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
