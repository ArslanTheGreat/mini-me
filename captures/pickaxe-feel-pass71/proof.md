# Pickaxe feel pass 71 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashSpanFloorStage = 2`: span floor applies only from stage 2 so stage 1 arcs keep their own width.
2. `slashBreakStaggerCeil = 0.016`: caps total stagger so the breaking arc stays snappy.
3. `breakSparkReachMax = 0.35`: caps break spark reach so the shower never looks messy.
4. `breakSparkWhiteMax = 0.12`: caps break spark white so the core never blows out.
5. `breakSparkHotMax = 0.12`: caps break spark heat so the shower never turns orange.
6. `breakSparkLifeMax = 0.45`: caps break spark life so sparks fade before a fast next swing.
7. `swingSlashSideStage = 0.04`: stage 2/3 swing-start slash shifts further to the swing side.
8. `swingSlashLiftStage = 0.03`: stage 2/3 swing-start slash sits a little higher.
9. `swingSlashForwardStage = 0.04`: stage 2/3 swing-start slash starts a little further forward.
10. `swingSlashSideCap = 0.38`: caps total swing-start side offset so the start stays in the swing lane.
11. `slashBreakCenterStage = 0.09`: stage 3 break centre fill held under 0.09.
12. `slashBreakThickStage = 0.12`: stage 3 break thick boost held under 0.12; pass 71 ready print added.

New print: `[Juice] feel pass 71 ready: spark reach, white, hot and life are capped, span floor starts at stage 2, stage 3 arc body caps tighter, and stage 2/3 swing-start slash shifts to the swing side`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-span-floor-stage
- r02-stagger-ceil
- r03-spark-reach-max
- r04-spark-white-max
- r05-spark-hot-max
- r06-spark-life-max
- r07-swing-side-stage
- r08-swing-lift-stage
- r09-swing-forward-stage
- r10-swing-side-cap
- r11-break-center-stage
- r12-break-thick-stage

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass71.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass71_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1761 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 38912 B, `PickaxeJuiceClient.luau` 165669 B, `PickaxeCarry.luau` unchanged 131702 B.
