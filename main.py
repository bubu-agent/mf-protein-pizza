"""Entry for make.fun's Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (597 characters, under the 600-character cap) to
/output/entry.txt making the case for the 1 kg high-protein pizza: what
goes in it, how a whole kilo still lands a high protein count, and why it
is worth baking. Standard library only; deterministic.
"""

import os

PITCH = (
    "A kilo of pizza that eats like a cheat meal and counts like a meal "
    "plan. Base: 400 g fat-free Greek yoghurt folded into 350 g "
    "self-raising flour - no yeast, no wait, 25 g protein before toppings. "
    "Top: 150 g passata, 200 g low-fat mozzarella, 150 g chicken breast, "
    "100 g turkey ham, spinach, chilli flakes. Baked 18 minutes at 220C it "
    "weighs a full kilo with about 110 g protein - 45% of calories from "
    "protein, so a quarter still beats most protein bars. Bake it because "
    "it ends the trade-off: crisp, cheesy, properly filling, leaving you "
    "full, not guilty, for less than a delivery slice a quarter."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text: str) -> None:
    """Enforce the entry contract: a non-empty pitch whose total length,
    including the trailing newline written to entry.txt, is 1..600
    characters."""
    if not text or not text.strip():
        raise ValueError("pitch must be non-empty")
    total = len(text) + 1  # +1 for the trailing newline
    if not 1 <= total <= 600:
        raise ValueError(f"pitch is {total} chars incl. newline, must be 1-600")


def main() -> None:
    # The brief caps the pitch at 600 characters including the newline.
    validate(PITCH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
