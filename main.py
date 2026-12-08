#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile."""

from pathlib import Path

SENTENCE = (
    "A man carrying six grocery bags still hip-checked the lift door open "
    "for me, then bowed like a five-star doorman accepting a tip nobody "
    "had offered."
)


def main() -> None:
    # A smile should arrive intact: refuse a blank or overlong line
    # rather than quietly handing the reader half a grin.
    if not SENTENCE.strip() or len(SENTENCE) > 280:
        raise ValueError("The sentence must fit within 1-280 characters.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
