#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt. Standard library only, fully deterministic:
the same bytes on every run.
"""

import os

JOKE = "My Slack status has said 'in a meeting' since March, and the new hires think it's my job title."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
