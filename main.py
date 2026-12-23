#!/usr/bin/env python3
"""empty-mug-texts-20261223

Writes one text message from an empty desk mug, begging its drinker for a
3 PM refill, to /output/entry.txt as required by competition.yaml.
"""
import os

MUG_TEXT = "it's 3pm, i'm bone dry, and you just reheated yesterday's coffee instead of asking me. we need to talk."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    text = MUG_TEXT.strip()
    if not text:
        raise ValueError("mug text is empty after stripping whitespace")
    if len(text) > 160:
        raise ValueError(f"mug text too long: {len(text)} chars (cap is 160)")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    print(f"text: {text!r}")


if __name__ == "__main__":
    main()
