# Pickaxe feel pass 68 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `firstSeamChipPitch = 12`: chip pitches 12 degrees off plane after the 20 degree tilt so the twist reads struck, not a square.
2. `slashLeadFollow = 0.03`: segment after the lead follows the lead reach so the forward arc stays joined.
3. `slashTailFollow = 0.02`: segment before the tail follows the tail draw so the back arc stays joined.
4. `slashBowGlintCap = 0.03`: caps the centre glint so it stays subtle.
5. `slashBowWhiteMax = 0.045`: caps stage 2/3 bow white so the stage boost stays subtle.
6. `firstSeamChipDarkCap = 0.06`: caps the dark tier chip hint so it stays a hint on obsidian/uranium.
7. `slashBreakSpan = 0.08`: breaking blow widens the arc span 8%.
8. `slashBreakBow = 0.03`: breaking blow deepens the crescent bow 3%.
9. `slashBreakLead = 0.03`: breaking blow reaches the lead tip 0.03 further.
10. `slashBreakWhite = 0.03`: breaking blow adds a 3% warm white lift at the bowed centre.
11. `slashBreakTail = 0.02`: breaking blow draws the tail 0.02 further in.
12. `slashBreakRim = 0.03`: breaking blow lifts the rim glint 0.03; pass 68 ready print added.

New print: `[Juice] feel pass 68 ready: chip pitches off plane, crescent joins follow lead and tail, glint and stage light stay capped, breaking blow arc reads stronger`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-chip-pitch
- r02-lead-follow
- r03-tail-follow
- r04-bow-glint-cap
- r05-bow-white-max
- r06-chip-dark-cap
- r07-break-span
- r08-break-bow
- r09-break-lead
- r10-break-white
- r11-break-tail
- r12-break-rim

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass68.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass68_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1716 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 37547 B, `PickaxeJuiceClient.luau` 155520 B, `PickaxeCarry.luau` unchanged 131702 B.
