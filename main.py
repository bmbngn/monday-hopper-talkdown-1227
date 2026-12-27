# SPDX-License-Identifier: MIT
"""Monday coffee-machine excuse, in the machine's own voice.

The joke avoids the stock warming-up / hating-Mondays angles: the beans
sat in the hopper all weekend, so the machine has to talk each one down
before grinding. Hopper, fridge hum and grinding keep it unmistakably a
coffee machine talking, and the punch lands on the final word.
"""

EXCUSE = (
    "My beans spent the weekend in the hopper listening to the fridge "
    "hum, so this Monday I'm talking each one down before it agrees "
    "to be ground."
)

MAX_CHARS = 160


def render() -> str:
    """Return the single excuse line, checked against the gate limit."""
    line = " ".join(EXCUSE.split())
    if not line:
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must be one line")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./output/."""
    import os

    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    excuse = render()
    written_to = write_entry(excuse)
    print(f"{excuse}  [{len(excuse)}/{MAX_CHARS} chars -> {written_to}]")
