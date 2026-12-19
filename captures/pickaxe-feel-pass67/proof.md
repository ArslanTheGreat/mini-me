# Pickaxe feel pass 67 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. Chip shape: `part.Shape = Enum.PartType.Block` in the first-hit chip branch; `part.Shape = Enum.PartType.Ball` restored after the branch for the hit-two weak spot.
2. `firstSeamChipWide = 1.25`: chip flake X size is 1.25x base (about 0.2375).
3. `firstSeamChipFlat = 0.55`: chip flake Z depth is 0.55x base (about 0.1045).
4. `firstSeamChipTilt = 20`: chip CFrame tilts 20 degrees so it reads angled.
5. `firstSeamChipEdge = 0.04`: chip mixes 4% toward 255,244,226 after white core and before dark hint.
6. `firstSeamChipSpin = 45`: chip tween adds a 45 degree CFrame twist while it fades.
7. `slashCrescentTurn = 8`: each slash segment turns around local Y by `rad(8 * cos(pi * t))` after bow/belly, so the curve reads smooth from the side.
8. `slashBowSoft = 0.03`: bowed centre pulls 3% back toward base colour after bowHeat, keeping it subtle.
9. `slashLeadReach = 0.06`: leading segment moves 0.06 outward along radial.
10. `slashTailDraw = 0.04`: trailing segments pull 0.04 inward along radial, tapering the crescent.
11. `slashBowGlint = 0.02`: bowed centre transparency lowers by bendBand * 0.02 after crestGlint.
12. `slashBowStage = 0.15`: bowWhite scales 1.15x on stage 2 and 3, clamped 0.2; pass 67 ready print added.

New print: `[Juice] feel pass 67 ready: first seam chip reads as a tilted spinning flake, crescent follows its curve with lead reach, tail draw and soft centre`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-chip-block-shape
- r02-chip-wide
- r03-chip-flat
- r04-chip-tilt
- r05-chip-warm-edge
- r06-chip-spin
- r07-crescent-turn
- r08-bow-soft
- r09-lead-reach
- r10-tail-draw
- r11-bow-glint
- r12-bow-stage

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass67.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass67_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1701 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`).
