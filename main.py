"""make.fun entry: Scene-Locked - The Milo Animation Formula.

Reads entry.txt (next to this file) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, printing it as well.
Gate: UTF-8 text, 1 to 1000 characters.
"""

import os

MAX_CHARS = 1000


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside gate 1..{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
