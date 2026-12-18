# Pickaxe feel pass 54 proof mockups (TEST ONLY)

Date: 18 Dec 2026. Lane: pickaxe (Buffy). TEST ONLY, 0 Studio Play frames, no save, no publish.

This folder holds by-eye SVG frame mockups for pass 54 feel and look changes in
`PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (BETA and map copies
byte-identical). The mockups show the target look and timing in code; they are not screenshots
from Studio.

- `shoulder-rest-frames.svg` - idle, walk, run, jump and landing shoulder rest mockups.
- `slash-linger-frames.svg` - swing clip timeline and slash frames from 0 ms to 900 ms, showing
  the new core band, leading-edge glint and stage-side start.
- `impact-frames.svg` - hit impact frames at 0, 50, 140 and 300 ms with star, sparks, chips,
  dust puff, impact frame bar and layered sound tick.
- `ore-vs-seam-impact.svg` - seam vs ore-node star read, warm gold ore star at 1.2x size.
- `round-01` .. `round-12` - per-round proof note and focused test name.
- `failing-first.log` - all 12 new tests failing before the code changes.
- `focused-pickaxe.log` - focused pickaxe suite run after the fixes.

The mockups are stateless SVG files generated from the code values; they do not claim Play
proof. Real Studio Play proof on TahaLaptop is still owed and stays listed in
`docs/PICKAXE-FEEL.md`.
