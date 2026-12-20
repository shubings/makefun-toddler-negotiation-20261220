"""One toddler negotiation line (max 120 characters).

Construction: real toddler bargaining logic -- a tiny concession (one
broccoli) traded for an outsized reward (the dinosaur book twice), then
an impossible third-party condition (the moon must apologize for
bedtime itself), which is exactly how a three-year-old closes a deal.
"""

import os

ENTRY = (
    "Fine, I eat one broccoli — but then dinosaur book TWICE, and the "
    "moon says sorry for making it bedtime."
)
LIMIT = 120  # contest cap; asserted before writing so edits stay safe


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
