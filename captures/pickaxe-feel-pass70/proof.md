# Pickaxe feel pass 70 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashBreakFollow = 0.015`: breaking blow adds lead follow so the wider tip stays joined.
2. `slashBreakTailFollow = 0.01`: breaking blow adds tail follow so the drawn tail stays joined.
3. `slashSpanFloor = 0.94`: swing span floor keeps stage 3 arcs from reading short.
4. `slashBreakThickMax = 0.14`: caps the breaking thick boost so stage 3 arcs never look bloated.
5. `slashBreakCenterMax = 0.10`: caps the breaking centre fill so the arc never smears wide.
6. `slashBreakStaggerMax = 0.005`: caps the breaking extra trail so it never feels slow.
7. `breakSparkUp = 0.12`: breaking blow sparks lift higher.
8. `breakSparkReach = 0.30`: breaking blow sparks reach wider.
9. `breakSparkSize = 0.12`: breaking blow sparks are bigger.
10. `breakSparkHot = 0.10`: breaking blow sparks run warmer.
11. `breakSparkWhite = 0.08`: breaking blow sparks carry a warm white core.
12. `breakSparkLife = 0.12`: breaking blow sparks live a little longer; pass 70 ready print added.

New print: `[Juice] feel pass 70 ready: break joins follow, span floor and break caps keep the arc clean, breaking blow sparks lift higher, reach wider, run bigger, warmer, whiter and last a little longer`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-break-lead-follow
- r02-break-tail-follow
- r03-span-floor
- r04-thick-cap
- r05-center-cap
- r06-stagger-cap
- r07-spark-up
- r08-spark-reach
- r09-spark-size
- r10-spark-hot
- r11-spark-white
- r12-spark-life

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass70.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass70_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1746 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 38416 B, `PickaxeJuiceClient.luau` 162263 B, `PickaxeCarry.luau` unchanged 131702 B.
