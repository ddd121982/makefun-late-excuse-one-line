"""Entry for the make.fun bounty "The Funniest One-Line Late Excuse".

The joke picks one universally familiar embarrassment — waving back at
someone who was not waving at you — and escalates it to the only
proportionate response: leaving town. It ends on that action rather
than explaining why it is funny, and it sounds like something a person
would actually say while walking in late.
"""

import os

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "so I had to move to a new town."
)

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
