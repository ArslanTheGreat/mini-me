# Pickaxe feel pass 65 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `isDarkTier()` helper in PickaxeJuiceClient: true only for obsidian and uranium profile keys; placed after `profileNow()`.
2. `weakSpotDarkHint = 0.06`: dark tiers add 6% tier glow after the pass 64 weak spot tier calm.
3. `breakShadeDarkHint = 0.05`: dark tiers add 5% tier glow after the pass 64 shade tier calm and before ore gold warm.
4. `breakDustDarkHint = 0.03`: dark tiers add 3% tier glow after ore/seam dust calm.
5. `breakShadeBeat = 0.02`: floor lifts capped shade hold to 0.02 s (cap room 25% of seconds); total with pad 0.27 s.
6. `breakDustBeat = 0.03`: floor lifts capped dust hold to 0.03 s (cap room 10% of seconds); total with pad 0.50 s.
7. `weakSpotGapMargin = 0.03`: extra cap room before fastest 0.703 s swing; hold 0.04 s, total with pad 0.64 s, clearance 0.063 s.
8. `weakSpotBeatMin = 0.03`: minimum weak spot hold inside the gap-margin cap room.
9. `impactStarTierTint = 0.04`: star bars mix 4% toward tier glow after white core.
10. `impactRingTierTint = 0.04`: ring mixes 4% toward tier glow after white mix.
11. `impactCrackTierTint = 0.03`: crack mixes 3% toward tier glow after ore warm branch.
12. `impactDustTierTint = 0.03`: plain impact dust mixes 3% toward tier glow after base dust calm; pass 65 ready print added.

New print: `[Juice] feel pass 65 ready: dark tier hint restored on obsidian and uranium, short hold beats read, weak spot clears before fast swing, star ring crack and impact dust carry tier hint`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-dark-tier-guard
- r02-weak-spot-dark-hint
- r03-break-shade-dark-hint
- r04-break-dust-dark-hint
- r05-break-shade-beat
- r06-break-dust-beat
- r07-weak-spot-gap-margin
- r08-weak-spot-beat
- r09-impact-star-tier
- r10-impact-ring-tier
- r11-impact-crack-tier
- r12-impact-dust-tier

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass65.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass65_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1651 OK (skipped 211) before merge; 1671 OK (skipped 211) after clean origin merge.
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 65 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).

## Merge note

Origin had moved to `4aa00eefd` (card look pass 38, NPC pass 38, origin pickaxe pass 56 guards). Merge kept both sides: pickaxe pass 56 guards auto-merged into `PickaxeCarry.luau` (131702 B) and `PickaxeJuiceClient.luau` (144775 B); `PickaxeJuice.luau` unchanged at 36221 B; all three BETA/map pairs `cmp` equal; focused pickaxe rerun on merged tree 1671 OK (skipped 211); pass 65 tests 15 OK; movement with base 65 OK.
