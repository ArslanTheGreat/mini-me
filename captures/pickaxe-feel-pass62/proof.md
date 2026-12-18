# Pickaxe feel pass 62 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. Separate `HG_BreakDust` pool (`made.breakDust`), guarded in `poolIntact`, destroyed with old pool, cleared in `clearLook`.
2. `breakDust` writes only `made.breakDust`, so plain impact dust is not cancelled.
3. `breakDustTint = 0.18` toward the hit colour.
4. `oreBreakDustWarm = 0.12` via `state.impactOreHit` set in `onImpact` around the break block and cleared after and in `clearLook`.
5. `weakSpotWhite = 0.22` white core after hit-colour tint.
6. `weakSpotTierTint = 0.08` toward `profileNow().glow`.
7. `weakSpotHold = 0.18` delay on fade tween, cleanup waits `seconds + holdDelay + 0.05`.
8. `breakShadeEdge = 0.12` toward warm grey 92,82,70.
9. `breakShadeTier = 0.10` toward `profileNow().glow`.
10. `breakDustWhite = 0.06` toward warm white 255,248,236.
11. `slashRimWhite = 0.04` on the outer rim.
12. `slashLeadWhite = 0.05` on the leading tip.

New print: `[Juice] feel pass 62 ready: separate break dust pool, break dust tint/warm/white, shade edge/tier, weak spot white/tier/hold, slash rim/lead white`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-break-dust-pool
- r02-break-dust-own-pool
- r03-break-dust-tint
- r04-ore-break-dust-warm
- r05-weak-spot-white
- r06-weak-spot-tier-tint
- r07-weak-spot-hold
- r08-break-shade-edge
- r09-break-shade-tier
- r10-break-dust-white
- r11-slash-rim-white
- r12-slash-lead-white

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass62.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass62_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; focused pickaxe suite 1586 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` 62 tests OK with pass 62 base.
- BETA and map copies byte-identical (`cmp`).
