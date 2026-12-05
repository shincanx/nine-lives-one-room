"""The Hundred-Play Pitch Jam — entry 1.

Writes one four-line game pitch (<=120 words, <=800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: Name, Hook, Core loop, Why replay.
"""

import os

PITCH = (
    "Name: Nine Lives, One Room\n"
    "Hook: You are a cat burglar who is also, literally, a cat - nine "
    "lives, one room, and a shelf full of things that do not belong to you.\n"
    "Core loop: In the first 30 seconds you swipe the shiniest thing on "
    "the shelf while the furniture slides into new hiding spots and traps.\n"
    "Why replay: Each death mutates the room based on how you died - "
    "drown in the fishtank and it floods; get caught in the mousetrap "
    "and they multiply - so all nine lives play differently."
)


def main() -> None:
    # Gate: the pitch must be exactly four lines, 1-800 chars, not blank.
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert len(PITCH.strip().splitlines()) == 4, "pitch must be 4 lines"
    assert PITCH.strip(), "pitch must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
