"""Luxury vanilla coffee room scent recipe (r4).

Dry-warmed, not simmered: toasted rice carries the scent and
releases it slowly, so vanilla stays soft instead of turning
syrupy and coffee stays toasted instead of bitter.
"""

import os

RECIPE = """Velvet Vanilla Coffee Room Scent

40g short-grain rice; 18g dark-roast beans, cracked coarse; 1 vanilla pod, seeds scraped, pod chopped; 12g dark brown sugar; 1 tsp cocoa; 1 cardamom pod, crushed; 3cm orange zest, no pith; pinch salt.

1. Toast rice dry, medium-low, 6 min, stirring, till pale gold; cool 5 min.
2. Rub vanilla seeds into sugar till damp; add pod, coffee, cocoa, cardamom, zest, salt, rice.
3. Seal 12h: vanilla sugar coats grains and beans, melding the notes.
4. Warm in shallow ovenproof dish, 80C/175F, 20 min, stir halfway. Re-warm 10 min daily; replace in 5 days.

Scent: vanilla cream over toasted coffee and cocoa, bright cardamom-orange, warm rice beneath: a quiet hotel cafe, never syrupy or bitter. Room only; never eat, apply to skin, or leave warming unattended.
"""


def _write(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


def main():
    print(RECIPE, end="")
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", os.path.join(os.getcwd(), "output")])
    for directory in candidates:
        try:
            _write(directory)
        except Exception:
            continue


if __name__ == "__main__":
    main()
