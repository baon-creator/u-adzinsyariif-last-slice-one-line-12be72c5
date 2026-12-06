"""Last Slice, One Line — entry for u-adzinsyariif-last-slice-one-line-12be72c5.

Writes the one-liner to /output/entry.txt. Pure stdlib; no third-party
imports. The output directory itself is never deleted or re-permissioned.
"""

import os

ENTRY = "They closed the lid on me at 2 a.m. and called it a party — I've been auditioning for the fridge light ever since."


def main():
    # Gate: /output/entry.txt must be 1-140 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
