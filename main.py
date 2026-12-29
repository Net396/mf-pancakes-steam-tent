"""One-Line Recipe for the Perfect Pancakes.

The line has to be cookable as written, so it carries the
ratio, the leavening, a rest, the pan heat and the flip cue.
The remembered trick is tenting the stack so the steam that
would dry the top pancake keeps the whole pile tender.
"""
import os

# Gemini (Auto) suggested tenting under foil; I kept that and
# swapped in buttermilk plus a five-minute rest, because the
# batter needs the pause more than it needs extra sugar;
# lumps are fine, overmixing is what makes pancakes tough.
TEXT = (
    "Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder, 1 egg "
    "and 3/4 cup buttermilk until lumpy, rest 5 minutes, fry in "
    "butter on medium-low until bubbles stay open, flip once, "
    "tent under foil."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
