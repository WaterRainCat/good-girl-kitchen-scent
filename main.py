#!/usr/bin/env python3
"""Write the Good Girl-inspired kitchen perfumery recipe to entry.txt.

Pure standard library. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
The file is written atomically (temporary file + rename) with mode 0644.
"""

import os
import tempfile

RECIPE = """Good Girl-Inspired Perfume, 30 g (inspired-by only)
Top: almond, coffee. Heart: tuberose, jasmine sambac. Base: tonka bean,
cacao, vanilla. Only these notes.
Use cosmetic-grade, alcohol-based extracts (water/glycerin ones cloud).
Weigh on a 0.1 g scale into a dark-glass bottle:
perfumer's alcohol (carrier) 25.0 g
vanilla extract 1.6 g
coffee extract 1.1 g
tonka bean extract 0.8 g
cacao extract 0.7 g
almond extract 0.3 g
jasmine sambac oil 0.3 g
tuberose oil 0.2 g
Total 30.0 g.
Mix: alcohol first, then vanilla/tonka/cacao, jasmine sambac/tuberose,
coffee/almond. Cap, shake 30 seconds, label with the date.
Cure sealed, cool and dark, 14 days: shake daily for 7 days, then
leave still. If cloudy, rest 48 hours, filter into a spray bottle.
Safety: external use only; flammable. Keep from eyes, broken skin,
children and flame. Patch-test the finished perfume: one drop inside
the elbow, wait 24 hours; skip if redness, itching or burning occurs.
Store dark; use within 6 months.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(RECIPE)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
