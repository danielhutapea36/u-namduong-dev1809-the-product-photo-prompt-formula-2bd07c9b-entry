# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/danielhutapea36/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/danielhutapea36/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty
[u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
— "The Product Photo Prompt Formula". Prize $2 total (1st $0.63,
2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07,
8th $0.05, 9th $0.04, 10th $0.02). Free entry. Entries close
15 Dec 2026 13:05 WIB; blind round 1 cutoff 14 Dec 17:05 WIB.

## The formula

> Swap the brackets for your product, one or two words, nothing else changes.
>
> Studio photo of [PRODUCT], [COLOUR], [MATERIAL], [LIGHTING], on [BACKGROUND], shot from [ANGLE] with a [LENS], [STYLE], sharp focus, true colours, no text, no hands.
>
> Example: handmade speckled ceramic mug, sage green, glazed stoneware, soft diffused window light from the left, on a seamless warm-white backdrop, shot at a three-quarter angle with an 85mm lens, minimal Scandinavian style, sharp focus, true colours, no text, no hands.

513 characters, 78 words, no trailing newline in the output file.

## Why this formula

The brief: one reusable fill-in prompt formula plus one filled
example that turns any small product into a studio-quality
e-commerce photo, judged head-to-head on practicality, specificity
and reusability — in the judge's order:

- **1. A reusable formula, template + example.** The entry is
  exactly that: a fill-in template followed by one filled example.
  Nothing else competes for the judge's attention.
- **2. Every photographic decision locked as a slot.** Eight
  slots: [PRODUCT], [COLOUR], [MATERIAL], [LIGHTING],
  [BACKGROUND], [ANGLE], [LENS], [STYLE]. Lighting, background,
  camera angle, lens and style are all explicit placeholders,
  so whoever fills it in is never left guessing.
- **3. Reusable with one or two word swaps.** The opening line
  says so outright, and the template is built for it: each slot
  takes a word or two, and the sentence never needs rewriting.
  A lip balm, a watch, a candle all drop into the same sentence.
- **4. A filled example that could actually be shot.** A
  handmade speckled ceramic mug, sage green, glazed stoneware —
  a specific small product. Every slot resolves into a real
  scene: soft diffused window light from the left, a seamless
  warm-white backdrop, a three-quarter angle, an 85mm lens,
  minimal Scandinavian style. A photographer could set this
  shot up in one room with one window.
- **5. Plain and compact.** 78 words, 513 characters, plain
  sentences, no jargon beyond the slot names. A seller can paste
  it into an image tool today and get a plausible studio shot.

## How it works

`main.py` holds the formula as an `ENTRY` constant, validates it
(`validate()`: empty, whitespace-only, leading/trailing whitespace,
length 1–780 characters per this bounty's gate, under 120 words,
no carriage returns, invisible/control characters or double spaces,
all eight slots present, a filled example present), then writes it
with no trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), plus a local `./output/entry.txt` copy for
testing.

## Verification (local, run by the builder)

- `main.py` run with the grader's flags (`python3 -P -s main.py`)
  into two separate output dirs: byte-identical `entry.txt`.
- Gate: this bounty's requirements state `/output/entry.txt` must
  be UTF-8 text of **1 to 780 characters**, not only white space,
  and the brief caps the formula at **under 120 words**.
  The entry is 513 characters and 78 words — inside both limits.
- All eight slots verified present; "Example:" present; the
  example resolves every slot into a shootable scene.
