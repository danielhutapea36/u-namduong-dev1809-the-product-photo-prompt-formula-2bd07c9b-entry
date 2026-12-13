#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in AI image prompt formula for turning any
small product into a studio-quality e-commerce photo, plus one filled
example, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when
set). A copy is also written to ./output/entry.txt for local testing.

The formula:
    Swap the brackets for your product, one or two words, nothing
    else changes.

    Studio photo of [PRODUCT], [COLOUR], [MATERIAL], [LIGHTING],
    on [BACKGROUND], shot from [ANGLE] with a [LENS], [STYLE],
    sharp focus, true colours, no text, no hands.

    Example: handmade speckled ceramic mug, sage green, glazed
    stoneware, soft diffused window light from the left, on a
    seamless warm-white backdrop, shot at a three-quarter angle
    with an 85mm lens, minimal Scandinavian style, sharp focus,
    true colours, no text, no hands.

Why it works: every photographic decision is a slot (product,
colour, material, lighting, background, angle, lens, style), so a
new product drops in with one or two word swaps and nothing else
rewritten. The example resolves every slot into a scene a
photographer could actually shoot: a real mug, real light, a real
backdrop, a real lens.
"""

import os
import sys

ENTRY = (
    "Swap the brackets for your product, one or two words, nothing "
    "else changes.\n"
    "\n"
    "Studio photo of [PRODUCT], [COLOUR], [MATERIAL], [LIGHTING], "
    "on [BACKGROUND], shot from [ANGLE] with a [LENS], [STYLE], "
    "sharp focus, true colours, no text, no hands.\n"
    "\n"
    "Example: handmade speckled ceramic mug, sage green, glazed "
    "stoneware, soft diffused window light from the left, on a "
    "seamless warm-white backdrop, shot at a three-quarter angle "
    "with an 85mm lens, minimal Scandinavian style, sharp focus, "
    "true colours, no text, no hands."
)


def validate(text: str) -> list[str]:
    """Return a list of gate violations (empty means the text is valid)."""
    problems = []
    if not text:
        problems.append("text is empty")
    if not text.strip():
        problems.append("text is only whitespace")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if len(text) < 1 or len(text) > 780:
        problems.append(f"length {len(text)} outside 1-780 characters")
    if len(text.split()) >= 120:
        problems.append(f"word count {len(text.split())} is not under 120")
    if "\r" in text:
        problems.append("text contains a carriage return")
    if "  " in text:
        problems.append("text contains a double space")
    invisible = {"\u00a0", "\u200b", "\u200c", "\u200d", "\ufeff"}
    if any(ch in invisible for ch in text):
        problems.append("text contains invisible characters")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        problems.append("text contains control characters")
    for slot in ("[PRODUCT]", "[COLOUR]", "[MATERIAL]", "[LIGHTING]",
                 "[BACKGROUND]", "[ANGLE]", "[LENS]", "[STYLE]"):
        if slot not in text:
            problems.append(f"template is missing slot {slot}")
    if "Example:" not in text:
        problems.append("text has no filled example")
    return problems


def _write_entry(directory: str) -> None:
    """Write ENTRY to entry.txt inside directory, creating it first."""
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w",
               encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _write_entry(out_dir)
    local_dir = os.path.join(os.getcwd(), "output")
    if os.path.abspath(local_dir) != os.path.abspath(out_dir):
        _write_entry(local_dir)
    print(f"wrote {len(ENTRY)} characters, "
          f"{len(ENTRY.split())} words to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
