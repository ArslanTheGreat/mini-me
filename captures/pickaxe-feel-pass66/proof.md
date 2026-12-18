# Pickaxe feel pass 66 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `firstSeamChipSeconds = 0.18`, `firstSeamChipSize = 0.19`: the `count < needHits` branch in `weakSpot` shows a small warm chip on the first seam hit instead of hiding the pooled part.
2. `firstSeamChipTint = 0.12`: chip mixes 12% toward the hit colour.
3. `firstSeamChipWhite = 0.30`: chip mixes 30% toward white so it reads on dark rock.
4. `firstSeamChipGrow = 1.55`: chip pops to 1.55x size as it fades.
5. `firstSeamChipLift = 0.06`: chip sits 0.06 studs above the hit point.
6. `firstSeamChipAlpha = 0.06`: chip starts close to opaque.
7. `firstSeamChipPad = 0.05`, `firstSeamChipMaxLife = 0.55`: chip seconds capped to `min(firstSeconds, max(0.04, chipMaxLife - chipPad))`; cleanup delayed by `chipSeconds + chipPad` and cancels tween then parks the part. Worst case 0.55 s total, under the fastest 0.703 s swing gap.
8. `firstSeamChipDarkHint = 0.05`: obsidian and uranium add 5% glow after the white core.
9. `slashCrescentBow = 0.05`: slash mid-arc segments bow toward the camera.
10. `slashCrescentBelly = 0.06`: slash mid-arc depth grows 6%.
11. `slashBowWhite = 0.03`: bowed centre mixes 3% warm white after core white.
12. `slashBowHeat = 0.04`: bowed centre mixes 4% hot hit colour after bow white; pass 66 ready print added.

New print: `[Juice] feel pass 66 ready: first seam hit chip reads stronger, slash crescent bows and catches warm light at its centre`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-first-seam-chip
- r02-chip-hit-tint
- r03-chip-white-core
- r04-chip-grow
- r05-chip-lift
- r06-chip-alpha
- r07-chip-gap-cap
- r08-chip-dark-hint
- r09-slash-crescent-bow
- r10-slash-crescent-belly
- r11-slash-bow-white
- r12-slash-bow-heat

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass66.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass66_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1686 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`).
