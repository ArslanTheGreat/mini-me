# Pickaxe feel pass 64 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `weakSpotTierCalm = 0.06`: 6% mix toward warm off-white 255,244,226 after edge white, calming the ~14% tier hint.
2. `breakShadeTierCalm = 0.08`: 8% mix toward dark neutral 54,46,38 after shade tier boost and before ore warm.
3. `breakDustTierCalm = 0.04`: 4% mix back toward base dust 150,138,122 after break dust tier tint.
4. `breakShadeHoldMax = 0.02`: caps break shade hold share to about 0.004 s; total with pad about 0.254 s.
5. `breakDustHoldMax = 0.05`: caps break dust hold share to about 0.021 s; total with pad about 0.491 s.
6. `weakSpotHoldMax = 0.15`: caps weak spot hold share to about 0.083 s.
7. `clearOreCue()`: sets `state.impactOreHit = false`; called at the top of `onImpact` before validation, duplicate check and ore set; end clear after `floatNumber` kept.
8. `bindTool` and `releaseTool` clear `state.impactOreHit = false` at tool boundaries; `clearLook` still clears.
9. `seamBreakDustCalm = 0.04`: seam break dust returns 4% toward base dust when `state.impactOreHit ~= true`.
10. `impactDustCalm = 0.03`: plain impact dust returns 3% toward base dust after white lift.
11. `oreBreakDustCalm = 0.03`: ore break dust returns 3% toward warm dust 188,166,130 after tier calm.
12. `weakSpotMaxLife = 0.62`: caps weak spot hold delay so total life with 0.05 pad is 0.67 s, under the fastest 0.703 s swing gap.

New print: `[Juice] feel pass 64 ready: tier calm mixes, hold caps and weak spot life cap, ore flag cleared on hit start and tool swap, seam dust calm, ore dust calm`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-weak-spot-tier-calm
- r02-break-shade-tier-calm
- r03-break-dust-tier-calm
- r04-break-shade-hold-cap
- r05-break-dust-hold-cap
- r06-weak-spot-hold-cap
- r07-ore-flag-hit-start-clear
- r08-ore-flag-tool-swap-clear
- r09-seam-break-dust-calm
- r10-impact-dust-calm
- r11-ore-break-dust-calm
- r12-weak-spot-life-cap

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass64.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass64_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1636 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 64 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).
