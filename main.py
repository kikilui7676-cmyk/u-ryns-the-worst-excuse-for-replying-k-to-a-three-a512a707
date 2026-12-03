"""Write the winning one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "You poured your heart out for three paragraphs and I gave you k, which in my family is basically a marriage proposal."

# The exact bytes the entry file holds: the line plus one trailing newline.
OUTPUT_TEXT = LINE + "\n"


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(OUTPUT_TEXT)


if __name__ == "__main__":
    main()
