"""Entry for the make.fun bounty "The Funniest One-Line Late Excuse".

Choice: one familiar embarrassment (waving back at a non-wave),
escalated to the only proportionate response — leaving town.
It ends on that action, never explains the joke, and reads like
something said while actually walking in late.
"""

import os

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "so I had to move to a new town."
)

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY and ENTRY == ENTRY.strip(), "entry must be one trimmed line"
assert ENTRY.endswith("."), "entry must end with a full stop"
assert len(ENTRY.split()) <= 25, f"entry too wordy: {len(ENTRY.split())} words"


def main() -> None:
    # Prefer the platform output dir; fall back to ./output only on OSError,
    # and surface the error if neither location is writable.
    last_error: OSError | None = None
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            break
        except OSError as exc:
            last_error = exc
    else:
        raise last_error  # type: ignore[misc]
    print(ENTRY)


if __name__ == "__main__":
    main()
