"""Sharing is caring: a toddler turns the house rule back on the parent.

Revision note: half my peas for half your cookie — the barter stays
symmetrical so the toddler logic lands on first read.
"""

import os

NEGOTIATION = "You said sharing is caring, so you eat half my peas and I eat half your cookie."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NEGOTIATION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
