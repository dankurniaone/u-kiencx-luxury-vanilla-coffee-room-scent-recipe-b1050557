import os

TEXT = """Vanilla Coffee Room Scent

Lightly crack 40g whole coffee beans, not ground, so the coffee stays mellow. Rub seeds from 1 split vanilla pod into 12g dark brown sugar. Mix with beans, pod in 1cm pieces, 20g rice toasted dry 3 minutes and cooled, 6g cocoa nibs, 2g dried orange peel and 1/2 broken cinnamon stick. Rice carries the scent and keeps the blend dry. Seal 24 hours.
Warm 20g (about 2 tablespoons) in a heatproof dish at 80C for 20 minutes, or on a radiator for 1 hour. Shake before use, cool and return to jar. After 2 weeks, stir in seeds from 1/2 vanilla pod.
Room scent only: do not eat, drink or apply to skin. Keep dry, away from flame.
Scent: vanilla first, then warm espresso and cocoa, a faint orange lift last. A quiet patisserie, with nothing bitter or sugary taking over.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
