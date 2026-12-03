"""The Worst Excuse for Replying k to a Three-Paragraph Message."""

import os

ENTRY = "Sorry, my keyboard only had one letter of emotional energy left and it spent it on 'k' \u2014 the other 25 letters are still in therapy."

assert ENTRY.strip() and len(ENTRY) <= 280 and "\n" not in ENTRY

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
