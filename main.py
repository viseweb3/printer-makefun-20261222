"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again — one line, written exactly, no trailing newline."""
import os

ENTRY = "I jammed on page 2 because page 1 said 'URGENT' in 14-point bold, and frankly nobody who respected me would talk to me like that."
assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip()

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
