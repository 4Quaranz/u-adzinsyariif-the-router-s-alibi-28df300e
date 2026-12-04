"""The Router's Alibi — one funny line, in the router's own voice.

Entry for make.fun's "The Router's Alibi" bounty ($2.20, winner takes all).
The router explains why it dropped the connection at the worst moment.

The grader runs this program and reads /output/entry.txt: one line, at most
140 characters, UTF-8. The output directory comes from OUTPUT_DIR when the
harness sets it, and defaults to /output.
"""

import os

ENTRY = "I didn't drop you, I just needed a minute alone. Twenty-seven devices, one of me, and someone streaming in 4K."


def main() -> None:
    # The brief allows one line of at most 140 characters.
    assert "\n" not in ENTRY and len(ENTRY) <= 140
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
