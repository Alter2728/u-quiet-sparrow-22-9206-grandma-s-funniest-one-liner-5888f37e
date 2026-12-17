"""Lots of Love -- entry for make.fun's "Grandma's Funniest
One-Liner" bounty.

Writes one text (1-120 characters) to entry.txt in the output
directory. The same bytes are written on every run.

The joke is grandma's typing itself: she reads LOL as 'lots of
love', deploys it in the worst possible place, and apologises in
the third person. One read, warm and mortifying at once.
"""

import os

TEXT = (
    "Honey, I typed 'LOL' at your uncle's funeral photo. "
    "I thought it meant lots of love. Grandma is sorry."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.startswith("Honey,"), "grandma opens with an endearment"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
