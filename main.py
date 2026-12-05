"""Turn $25 into more in 7 days: one-line money plan.

The entry is a concrete, checkable flip: buy five thrifted mugs for $15,
spend $10 on paint, hand-paint them and sell each for $12 on Marketplace.
Five sales by Friday turn $25 into $60, and any mug that does not sell
drops to $8 on Saturday so the week still ends ahead.

The program writes that single line to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output), checks the
gate itself -- 1 to 240 characters, not only whitespace -- and then reads
the file back to verify the round-trip matches the entry exactly.
"""

import os

ENTRY = (
    "Spend $15 on five thrifted mugs and $10 on paint Monday, "
    "hand-paint and list each for $12 on Marketplace \u2014 five sales "
    "by Friday turn $25 into $60; unsold mugs drop to $8 on Saturday."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert 1 <= len(ENTRY) <= 240, "entry outside 1-240 characters"
    assert ENTRY.strip(), "entry is only whitespace"
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
