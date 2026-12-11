"""The 3-Ingredient Home Recipe That Tastes Expensive (v3).

Writes one recipe line to /output/entry.txt: cacio e pepe, three cheap
ingredients (spaghetti, pecorino romano, black pepper) lifted by one
precise technique — toast the pepper, whisk the cheese with starchy
pasta water off the heat into a silk cream, fold in hot pasta.

Evolution of the v2 best version: the only change is the pasta itself —
"spaghetti" becomes "200g hot spaghetti", the exact quantity (classic
2:1 pasta-to-cheese ratio against 100g pecorino) plus the heat cue that
keeps the pecorino melting into a silk cream instead of seizing.
"""

import os

ENTRY = (
    "Toast 2 tsp black pepper 60 seconds, whisk 100g pecorino romano "
    "with 1/2 cup starchy pasta water off heat into a silk cream, "
    "fold in 200g hot spaghetti."
)

# Sealed scorer gate for this bounty: 1-160 characters.
MAX_CHARS = 160


def main() -> None:
    text = ENTRY
    data = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
