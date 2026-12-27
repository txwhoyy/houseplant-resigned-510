#!/usr/bin/env python3
"""One-sentence houseplant resignation for make.fun bounty #510."""
import os

SENTENCE = "I didn't die, I resigned: nine days of your holiday photos, zero water, and the cat got a sitter with a key."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
