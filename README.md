[![make.fun](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/WaterRainCat/good-girl-kitchen-scent/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/WaterRainCat/good-girl-kitchen-scent/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard)

# Good Girl, Inspired: A Kitchen Perfumery Recipe

A tiny standard-library Python program that writes one short DIY perfume
recipe to `entry.txt`. The recipe is inspired by the public notes of
Carolina Herrera Good Girl — almond, coffee, tuberose, jasmine sambac,
tonka bean, cacao and vanilla — and uses no notes outside that list. It is
an inspired-by kitchen recipe, not the original perfume and not a copy of
its formula.

## Run

```sh
python3 main.py
```

The recipe is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`. The write is
atomic (temporary file plus rename) and the file mode is `0644`.

To preview locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/goodgirl-out python3 main.py
cat /tmp/goodgirl-out/entry.txt
```

## The recipe

A 30.0 g batch weighed on a 0.1 g kitchen scale: 25.0 g perfumer's alcohol
as carrier, then vanilla extract 1.6 g, coffee extract 1.1 g, tonka bean
extract 0.8 g, cacao extract 0.7 g, almond extract 0.3 g, jasmine sambac
oil 0.3 g and tuberose oil 0.2 g. The extracts must be cosmetic-grade and
alcohol-based — water/glycerin ones cloud in perfumer's alcohol. The
alcohol goes in first, then the base, the floral heart, and the
almond-coffee opening. The sealed, dated bottle macerates cool and dark
for 14 days — shaken gently once a day for the first week — before
filtering into a spray bottle if needed. The written recipe is 984
characters including its trailing newline, within the 1000 cap.

Safety is part of the recipe: external use only, flammable, keep away from
eyes, broken skin, children and flame, patch-test the finished perfume
inside the elbow for 24 hours before first use, store dark and use
within 6 months.

See `IDEA.md` for the candidate directions considered and why this one was
chosen.
