# Pickaxe feel pass 67 look check

Source-based look review against the pass 67 code, `docs/PICKAXE-SHAPE.md` and the pass 66 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **First-hit chip reads as a struck flake, not a stray dot.** The pooled weak spot part was a Ball, so the pass 66 chip read as a round dot. Pass 67 sets `part.Shape = Enum.PartType.Block` in the chip branch, restores `part.Shape = Enum.PartType.Ball` after the branch so hit two still shows the ball weak spot, widens the flake 1.25x (`firstSeamChipWide`), flattens depth to 0.55x (`firstSeamChipFlat`), tilts it 20 degrees (`firstSeamChipTilt`) and adds a 45 degree twist while it fades (`firstSeamChipSpin`). A 4% warm off-white edge (`firstSeamChipEdge`) keeps the palette near the weak spot but still distinct.
- **Crescent reads curved from the side and tapers cleanly.** Pass 66's bow moved segments but left them flat on the arc plane, so side-on it could read skewed. Pass 67 turns each segment around local Y by `8 * cos(pi * t)` degrees (`slashCrescentTurn`), reaches the leading tip 0.06 outward (`slashLeadReach`), draws the trailing tail 0.04 inward (`slashTailDraw`) and adds a 0.02 centre glint (`slashBowGlint`).
- **Warm centre light stays subtle.** `slashBowSoft = 0.03` pulls the bowed centre 3% back toward base colour after the 3% white and 4% hot mixes. `slashBowStage = 0.15` lifts bow white only 15% on stage 2 and 3 (about 0.0345, clamp 0.2), so later hits read a little warmer without a flash.
- **Pass 66 watch items still hold.** Chip total stays 0.23 s default and 0.55 s worst case, clearing before a fast hit two. Dark hint stays 5% on obsidian and uranium only. Hints, 0.02 s shade beat, 0.03 s dust beat, 0.04 s weak spot hold and the 0.063 s weak spot gap before a fast uranium swing are unchanged.

## Still weird or worth a look (not changed in pass 67)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 67 tunes effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the first-hit chip reads as a small tilted flake and the hit-two weak spot is a round bloom again (ball shape restored); check the flake twist reads as a struck chip and not a spinning square; check the crescent curve looks smooth from the side and front and the lead/tail reach does not break the arc; check the centre glint and stage boost stay subtle; check the chip dark hint stays a hint on obsidian and uranium.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
