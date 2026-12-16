"""Print a vanilla-coffee room scent recipe and write it to /output/entry.txt."""

import os

ENTRY = """Velvet Vanilla-Coffee Room Scent
Need: 500 ml water; 2 tbsp dark-roast coffee; 1 vanilla pod, split, scraped; 1 tsp cocoa; 1 tbsp brown sugar; 1 cinnamon stick; 2 crushed cardamom pods; 5 cm orange peel, no pith; pinch sea salt.
1. Toast coffee, cinnamon, cardamom in a dry pan, low heat, 60 seconds, until fragrant, not smoking.
2. Add water, vanilla pod/seeds, cocoa, sugar, peel, salt; stir once.
3. Simmer uncovered, lowest heat, 20 minutes; add 100 ml hot water if below half. Never boil or leave unattended.
4. Rest 5 minutes; leave pan in room or strain into a bowl. Room scent only—never on skin/to drink. Discard after use.
Scent: silky vanilla first, deep coffee softened by cocoa/sugar, bright orange-cardamom lift, warm cinnamon beneath—quiet luxury, never bitter or sugary."""


def _check(text: str) -> str:
    """Gate self-check: UTF-8, 1-800 chars incl. trailing newline, required elements."""
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) + 1 <= 800, f"entry too long: {len(text) + 1} chars incl. newline"
    text.encode("utf-8")
    low = text.lower()
    for needle in (
        "vanilla", "coffee", "500 ml", "2 tbsp", "1 tsp", "1 tbsp",
        "room scent only", "never on skin", "scent:",
        "1. ", "2. ", "3. ", "4. ",
    ):
        assert needle in low, f"missing required element: {needle}"
    for banned in ("vodka", "ethanol", "rubbing alcohol", "apply to skin", "perfume oil"):
        assert banned not in low, f"flammable/skin element present: {banned}"
    return text


def main() -> None:
    text = _check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
