# Pickaxe feel pass 63 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `weakSpotTierBoost = 0.06`: second tier glow mix after the pass 62 8% hint (about 14% total).
2. `weakSpotEdgeWhite = 0.04`: warm white edge after the tier boost so the spot stays near white.
3. `breakShadeTierBoost = 0.04`: second tier glow mix after the pass 62 10% hint (about 14% total).
4. `breakDustTierTint = 0.05`: break dust picks up 5% held tier glow after the warm white mix.
5. `oreBreakShadeWarm = 0.10`: ore break shade warms 10% toward gold while `state.impactOreHit` is set.
6. `oreImpactFrameWarm = 0.06`: ore impact frame warms 6% toward gold while `state.impactOreHit` is set.
7. `state.impactOreHit` lifecycle: set right after `local oreHit`, cleared at the end of `onImpact` after `floatNumber`, also cleared in `clearLook`; covers the whole impact flash.
8. `oreImpactDustWarm = 0.08`: impact dust warms 8% toward gold on ore.
9. `impactDustWhite = 0.05`: plain impact dust lifts 5% toward warm white.
10. `slashTailWhite = 0.04`: slash tail lifts 4% toward warm white after tail heat.
11. `breakShadeHold = 0.15`: break shade holds 15% of its 0.20 s before collapsing; width step and cleanup wait.
12. `breakDustHold = 0.08`: break dust holds 8% of its 0.42 s before drifting; cleanup and reset wait.

New print: `[Juice] feel pass 63 ready: weak spot tier boost/edge white, shade tier boost/ore warm/hold, break dust tier tint/hold, ore flag full flash, impact dust warm/white, slash tail white`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-weak-spot-tier-boost
- r02-weak-spot-edge-white
- r03-break-shade-tier-boost
- r04-break-dust-tier-tint
- r05-ore-break-shade-warm
- r06-ore-impact-frame-warm
- r07-ore-flag-full-flash
- r08-ore-impact-dust-warm
- r09-impact-dust-white
- r10-slash-tail-white
- r11-break-shade-hold
- r12-break-dust-hold

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass63.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass63_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1621 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 63 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).
