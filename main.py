"""The printer explains itself: respect the machine, lose the jam."""

import os

PRINTER_SAYS = (
    "I jammed on page 2 because page 1 said 'URGENT' in 14-point "
    "bold, and frankly nobody who respected me would talk to me "
    "like that."
)
MAXIMUM = 160


def inspect(line):
    assert 1 <= len(line) <= MAXIMUM, len(line)
    assert "\n" not in line, "the printer speaks in one line"
    assert line.startswith("I jammed"), "first-person printer voice"
    assert "URGENT" in line, "the insult must be quoted"


def print_entry():
    inspect(PRINTER_SAYS)
    tray = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(tray, exist_ok=True)
    sheet = os.path.join(tray, "entry.txt")
    with open(sheet, "w", encoding="utf-8") as paper:
        paper.write(PRINTER_SAYS)


if __name__ == "__main__":
    print_entry()
