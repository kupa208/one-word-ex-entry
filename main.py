"""One Word From Your Ex - make.fun entry.

Writes exactly one word (1 to 24 chars) - the word the entrant's ex
would use to describe them - to /output/entry.txt.
"""
import os

WORD = "Almost."

def main() -> None:
    text = WORD.strip()
    assert 1 <= len(text) <= 24, f"entry must be 1-24 chars, got {len(text)}"
    assert " " not in text and "\n" not in text, "entry must be exactly one word"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run fallback: write next to this file so the entry is visible.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)

if __name__ == "__main__":
    main()
