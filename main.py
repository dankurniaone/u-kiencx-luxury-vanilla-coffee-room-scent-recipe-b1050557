"""Vanilla Coffee Reed Diffuser - luxury room scent recipe (r3)."""

RECIPE = """Vanilla Coffee Reed Diffuser

A warm, cafe-soft room scent: vanilla first, coffee underneath,
benzoin holding it together so it reads rich instead of sweet.

You need
- 100ml amber bottle
- 88ml diffuser base
- 6ml vanilla oleoresin
- 4ml coffee CO2 extract
- 2ml benzoin
- Reed sticks

Make it
1. Pour the 88ml base into the 100ml amber bottle.
2. Add 6ml vanilla oleoresin, 4ml coffee CO2, and 2ml benzoin.
   That is 100ml total: 88 + 6 + 4 + 2.
3. Cap and swirl gently until fully blended. Do not shake hard;
   you want it mixed, not foamy.
4. Rest 48h in a cool, dark place. This is where the vanilla and
   coffee stop smelling separate and start smelling like one scent.

Use it
- Insert 8 reeds for a living room, 6 reeds for a bedroom.
- Flip the reeds weekly to refresh the throw, over a sink so
  drips do not land on furniture.
- Place at chest height, away from direct sun and heat, so the
  scent moves through the room instead of pooling on the floor.
- Lasts 6-8 weeks. When the throw fades near the end, flip more
  often before adding fresh reeds.

Safety
Room scent only. Do not apply to skin, do not ingest, and keep
away from children, pets, open flame, and finished wood surfaces.
Wipe spills immediately; the oils can mark furniture.
"""


def main():
    print(RECIPE)
    for path in ("output.txt", "/tmp/output.txt"):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
