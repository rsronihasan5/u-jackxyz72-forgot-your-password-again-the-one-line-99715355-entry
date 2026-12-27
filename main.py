"""Entry for make.fun: Forgot Your Password Again: The One-Line Excuse

Writes one original line to /output/entry.txt.
Standard library only. Deterministic. Cleans only the output
directory's contents, never removes the directory itself.
"""

import os
import shutil
import sys

ENTRY = "I changed it in the dentist's chair, half numb, to something unforgettable; the anaesthetic wore off and took it with it. Again."
MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry fails the character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
