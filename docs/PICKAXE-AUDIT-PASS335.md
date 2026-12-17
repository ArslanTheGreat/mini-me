# Pickaxe chop audit pass 335 - 20 rounds on the pass 334 work and the Forge hit (TEST ONLY)

Owner: pickaxe stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. No Studio Play ran in this chat. The real Play match against clip 8860 is running on the laptop chat; rows
7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN.

The locked pose and grip values are visual only now. The audit target stays clip 8860: a short,
low, forward chop at the seam, shaft in fist, head up; contact targets are head +0.64 above
sole, +2.87 ahead of hip, grip 1.398, seam distance, head up. The prediction
`~5.14 / ~-0.04 / ~6.39` in `docs/PICKAXE-CONTACT-STUDY.md` is a comparison value only, not a
target.

## What pass 335 audited

The Forge-style stat-driven hit landed as `e2e51918` (pass 336 record): new
`src/shared/PickaxeHit.luau` owns `inRange(distance, facing, reach)` (reach 13, facing > 0.1),
`powerMeets(power, required)` (pick level against the seam or ore `Pick` attribute, min 1) and
`canHit`; `PhysicalMining.strike` / `nearestSeam` call it; timing constants come from
`PickaxeClip` (30 fps, 20 frames, contact frame 7 = 7/30 s). The locked pose values (shoulder
+60 / -30 / -30, contact roll -40, grip 0 out / 45 forward, twist +30, 20 frames at 30 fps,
contact frame 7, one hit per click) are unchanged and the pick head position takes no part in
the hit.

Two real faults were found and fixed with the smallest honest source change:

1. **Round 10: the swing clock missed frame 7.** `PickaxeSwing` compared the accumulated
   `state.elapsed` with `>= 7/30` and `>= 20/30` with no tolerance. Summing `dt = 1/30` seven
   times gives `0.2333333333333333`, one floating-point step below `7/30`
   (`0.23333333333333334`), so at a steady 30 fps the contact callback fired on tick 8 (frame 8,
   0.2667 s) instead of frame 7 (0.2333 s); at 60 fps it fired on tick 15 instead of 14, at
   90 fps tick 22 instead of 21, at 120 fps tick 29 instead of 28. The clip end was also late:
   at 90 fps tick 61 instead of 60. `PickaxeClip.patternStep` already used a `1e-6` tolerance
   for exactly this reason, but the swing did not. Fixed with `PickaxeSwing.CLOCK_EPS = 1e-6`
   on both comparisons; contact now fires exactly on frame 7 at 30/60/90/120 fps (144 fps lands
   on the first frame at or after 7/30, tick 34 = 0.2361 s, as any fixed frame grid must) and
   the clip ends on frame 20/40/60/80/96. The pose path is untouched.
2. **Round 06: `PickaxeHit.powerOf` returned NaN for NaN.** The old strike clamp
   `math.max(1, math.floor(need))` maps NaN to 1 in Luau; `powerOf` checked `n < 1`, which is
   false for NaN, and returned `math.floor(NaN) = NaN`, diverging from the pre-Forge clamp and
   its own "never under 1" comment. Fixed with `if not n or not (n >= 1) then return 1 end`.

One old-behaviour detail was checked and left as is: the first swing on a fresh server can be
refused as cooldown because `os.clock()` starts near zero and `lastSwing[player] or 0` makes
`since < tool.gap`. It is pre-existing, the refusal text is unchanged by the owner's rule, and
players join long after any server boot; it is recorded under New problems, not changed.

No number in the locked baseline, the clip table, the grip or the ladder changed. No movement
file, `RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibi/mine file or Studio
work was touched.

## Closed numbers used in pass 335

| item | value | source |
| --- | --- | --- |
| swing clip | **20** frames at **30** fps (0.6667 s), contact frame **7** = **7/30** s, follow **12** | `PickaxeClip`, `PickaxeHit` |
| reach | **13** studs, root to nearest point on the seam box | `PickaxeHit.REACH`, `Pickaxe.luau` `Reach` 13, client fallback 13 |
| facing arc | facing dot **> 0.1** (0.1 refused, 0.1000001 accepted) | `PickaxeHit.FACING_MIN` |
| level gate | pick level vs seam `Pick` attribute, both whole numbers min **1**, default requirement **1** | `PickaxeHit.powerOf` / `powerMeets`, `PhysicalMining.strike` |
| one hit per click | pattern 1 -> 2 -> 3 -> 1, second tap during swing ignored, one end at frame 20 | `PickaxeClip.patternTap` / `patternStep` |
| refusal texts | cooldown, bare hand, `This seam needs a %s.`, out of range, behind swing | `PhysicalMining.luau` (unchanged) |
| locked pose | shoulder pitch +60 / -30 / -30, roll 0 / -40 / 0, contact twist +30, root pitch cap 8, elbow -45 / -45 / -65, wrist -15 / +10 / +16 | `PickaxeClip.KEYS` / `STRIKES` / `WRIST_DEG` |
| locked grip | **0** out / **45** forward, `GRIP_FROM_BUTT_M` **0.10**, `GRIP_FROM_CENTRE` **0.3833** | `Pickaxe.luau` |
| contact study baseline | **5.14** above sole, **-0.04** aheadT, **+0.99** aheadF, **+2.64** rightT, **6.39** seam | `docs/PICKAXE-CONTACT-STUDY.md` |
| clip 8860 row 7 target | **+0.64** above sole, **+2.87** ahead of hip, grip **1.398** | `plans/CLIP-SPEC-v2.md`, `captures/pickaxe-clip-8860/proof.json` |

## Round log

### Round 01 - Tree, rebase, locked scope and suite baseline
**Roasted:** fetched `origin/main` and rebased first; the remote main had moved from the local
`2252748f` to `dda8c1ed`, so the stale local ref was refreshed explicitly and the branch fast-
forwarded to `dda8c1ed` (no conflict). `ea5c7d08` (movement audit pass 6), `e2e51918` (Forge
hit), `45efbc67` (pickaxe audit pass 4), `7db64881`, `fbddf08a`, `8d25e0e8`, `cdf8bb39` and
`d089e95a` are in history. A `luau` binary was installed into `.tools` from the pinned release
in `scripts/setup_tools.sh`, so the real-module Luau specs run here instead of skipping.
Focused pickaxe tests before edits: 192 tests pass with 2 skips (now 0 skips with Luau);
`test_bare_hands` / `test_pickaxe_forge_hit` / `test_pickaxe_pose_8860` /
`test_pickaxe_pass333_audit` 18 pass. Full suite baseline on the pulled tree: 2212 tests, 2
pre-existing failures (`test_every_push_posts` older headingless pushes, `test_standing_rules`
`BOARD-BOOFY.md` silence, off-limits here), 14 skipped. The `test_day_cycle` CaveLight 0.50
failure named in the brief is already fixed on the pulled tree at `dda8c1ed`.
**Fixed:** none.
**Verified:** TEST ONLY. Rebase up to date at `dda8c1ed`; prior pass docs and tests present; no
Studio Play pass. Before landing, origin/main moved several times (`9554d970` movement pass 7 / map pass 9,
`79c5197e` Live BETA mining wiring, `5fd3aaea` movement pass 8, `609d5a81` pickaxe pass 4 /
LUAU-LSP triage, `7beb725a` map pass 10, `a676bbe4` movement pass 9 / Lost Meridian round 3);
rebased onto the latest each time keeping both
sides of `BOARD-BUFFY.md`, `README.md` and `projects/hidden-gems/progress.json`, and dropped
stale duplicate test-count mirror lines in the feed.
**New problems:** none from the tree.

### Round 02 - Forge hit landing scope and module wiring
**Roasted:** re-read the `e2e51918` diff. The only game code is `PickaxeHit.luau` plus two
call sites in `PhysicalMining.luau` (`nearestSeam` uses `PickaxeHit.inRange(d, facing, REACH)`
and `strike` uses `not PickaxeHit.powerMeets(tierPick, need)`); `local REACH = 13` became
`local REACH = PickaxeHit.REACH`; the old inline `facing > 0.1` and `tierPick < need` copies
are gone. `default.project.json` maps `src/shared` to `ReplicatedStorage.Shared`, so the new
sibling is found by `script.Parent:WaitForChild("PickaxeClip")`. No movement, rig, BlockyBody,
save-lock or parked file is in the diff.
**Fixed:** none.
**Verified:** TEST ONLY. `test_pickaxe_pass335.py::test_round02_forge_hit_landing_scope_and_wiring`
checks the require, `REACH` source, project mapping and absence of the old literal.
**New problems:** none.

### Round 03 - Timing constants come from the locked clip
**Roasted:** ran the real `PickaxeClip` and `PickaxeHit` in Luau. `PickaxeHit.FPS` 30 equals
`PickaxeClip.FPS` 30, `FRAMES` 20 equals `LENGTH_FRAMES` 20, `CONTACT_FRAME` 7 equals
`PickaxeClip.CONTACT_FRAME` 7, `CONTACT_TIME` equals `7/30` and all three pattern rows carry
`PATTERN_CONTACT_FRAMES = { 7, 7, 7 }`. No duplicate timing literal in the hit module.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_round03_timing_constants_come_from_the_locked_clip` passes the real-module Luau check.
**New problems:** none.

### Round 04 - Range boundary and explicit reach
**Roasted:** real `PickaxeHit.inRange` at 13 studs true, 13.0001 and 13.01 false, 0 true;
explicit reach 9.99 refuses 10 and reach 10 accepts 10; nil reach falls back to 13; explicit
reach 20 accepts 20 and refuses 20.01; numeric string `"25"` is read; non-numeric distance or
nil facing refuse. The original test only checked 13 / 13.01 and the default reach; a stale
assertion of the form `inRange(20, 1, 20.01) == false` was wrong (reach 20.01 correctly
accepts 20) and was corrected to `inRange(20.01, 1, 20) == false`.
**Fixed:** test-only correction in `scripts/test/test_pickaxe_pass335.py` round 04.
**Verified:** TEST ONLY. `test_round04_range_boundary_and_explicit_reach` runs the real module.
**New problems:** none.

### Round 05 - Facing arc and refusal reason order
**Roasted:** real `PickaxeHit.inRange` refuses facing exactly 0.1 (the boundary is strict `>`),
accepts 0.1000001, 0.11 and 1.0, refuses 0.0 and -1.0. `canHit` reports `"range"` before
`"power"` for an out-of-arc tier-1 pick on a tier-5 seam, `"power"` for an in-arc short pick
and `"hit"` at the 13-stud / 0.11 edge. `FACING_MIN` is 0.1.
**Fixed:** none.
**Verified:** TEST ONLY. `test_round05_facing_arc_and_refusal_reason_order` runs the real module.
**New problems:** none.

### Round 06 - Level gate and NaN clamp (fix)
**Roasted:** `powerOf` / `powerMeets` / `canHit` run in Luau: tier 2 meets requirement 2,
tier 1 misses 2, 0 / -4 / nil clamp to 1, 2.9 floors to 2 and string `"4.8"` to 4. A NaN value
exposed a small real regression from the Forge refactor: the old `strike` clamp
`math.max(1, math.floor(need))` returns 1 for NaN in Luau, so a NaN pick or requirement was
tier 1 before; `PickaxeHit.powerOf` checked `n < 1` (false for NaN) and returned
`math.floor(NaN) = NaN`, breaking its own "whole number, never under 1" comment and changing
`powerMeets(NaN, 1)` from true to false. Fixed with `if not n or not (n >= 1) then return 1 end`.
**Fixed:** `projects/hidden-gems-beta/src/shared/PickaxeHit.luau` `powerOf` NaN clamp.
**Verified:** TEST ONLY. `test_round06_level_gate_and_nan_clamp_fix` runs the real module and
checks the new clamp line; the existing power tests still pass.
**New problems:** none.

### Round 07 - Server strike lands one hit per gap and leaves refusals clean
**Roasted:** ran the real `PhysicalMining.strike` headless in Luau through the shared harness.
A wood-tier pick on a tier-1 seam at 6 studs lands one hit (`MineStr` 0 -> 1). A second click
0.2 s later is refused with the unchanged text `the pick is still on cooldown, 0.70 s of 0.90 s
left` and leaves `MineStr` at 1. After 1.0 s a new click lands one more hit (`MineStr` 2). No
double hit from one click or one contact callback.
**Fixed:** none (cooldown path verified).
**Verified:** TEST ONLY. `test_round07_server_strike_one_hit_per_gap_and_refusal_untouched`
runs the real module headless.
**New problems:** on a fresh server `os.clock()` starts near 0 and `lastSwing[player] or 0`
reports a cooldown on the very first swing for the first ~0.9 s of server uptime (see round 20).

### Round 08 - True reach uses the nearest seam box point, not the pivot
**Roasted:** ran `PhysicalMining.strike` with a seam whose model pivot sits at `(0, 300, 300)`
(more than 400 studs away) while its box face is exactly 13.0 studs from the root: the hit
lands. At 13.01 studs it is refused, the seam stays untouched, and the refusal text is the
unchanged `nearest seam Seam_at1301 is 13.0 studs away, reach is 13 (aim 0.00,0.00,-1.00)`.
This proves `nearestSeam` measures to `Seams.closestOnBox` on the seam's own parts, not to the
pivot, and that 13 is the true reach edge.
**Fixed:** none.
**Verified:** TEST ONLY. `test_round08_true_reach_uses_the_seam_box_not_the_pivot` runs the
real module headless.
**New problems:** the refusal text prints `%.1f` distance, so a 13.01 rejection reads `13.0
studs away, reach is 13`; the text is required unchanged, recorded only.

### Round 09 - Seam `Pick` attribute and equipped tool tier
**Roasted:** ran the real `PhysicalMining.strike` headless. A stone tool (`Tier = "stone"`,
level 2) is refused on a seam with `Pick` 3 with the unchanged text `This seam needs a better
pick.`; lowering that seam to `Pick` 1 and striking again at the same clock lands, proving a
refusal does not spend the swing or set the cooldown. A copper tool (3) beats `BETA_Pick` 1 on
`Pick` 3, and a wood tool (1) loses on `Pick` 2 even when `BETA_Pick` 5, so the equipped tool
`Tier` is the source. Missing `Pick`, `Pick` 0 and `Pick` string `"2"` behave as 1, 1 and 2.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_round09_seam_pick_attribute_and_equipped_tool_tier` runs the real module headless.
**New problems:** `Config.picks` has only two names (`Starter pick`, `Guild pick`), so any seam
with `Pick` 3 or more always refuses with the generic `better pick` text; recorded only, text
and Config untouched.

### Round 10 - One hit per swing at contact frame 7 (fix)
**Roasted:** the existing test only pinned the source line for the contact check and the clip
pattern, never the swing clock itself. Ran the real `PickaxeClip` and `PickaxeSwing` headless
and drove the real `PreSimulation` loop with `dt = 1/fps`. Before the fix, floating-point
accumulation missed the exact frame: at 30 fps contact fired on tick 8 (pose frame 8, 0.2667 s)
instead of tick 7; 60 fps tick 15 instead of 14; 90 fps tick 22 instead of 21; 120 fps tick 29
instead of 28; and the clip end was late at 90 fps (tick 61). After the fix (`CLOCK_EPS =
1e-6` on the contact and length comparisons, the same tolerance `PickaxeClip.patternStep`
uses), contact fires once on ticks 7 / 14 / 21 / 28 / 34 and the swing ends on 20 / 40 / 60 /
80 / 96 at 30 / 60 / 90 / 120 / 144 fps, with `HG_ImpactFrame` 7, `HG_ImpactAt` at 7/30 and the
pose frame at 7 for the exact-frame rates (144 fps, the first frame at/after 7/30, reads frame
7.083). Holding the swing at the contact frame still fires exactly one impact. The old
comparison without the tolerance is asserted false at tick 7 in the same spec.
**Fixed:** `projects/hidden-gems-beta/src/shared/PickaxeSwing.luau` adds `CLOCK_EPS = 1e-6`
and applies it to the contact and end comparisons.
**Verified:** TEST ONLY.
`test_round10_swing_clock_fires_contact_at_frame7_and_ends_at_frame20` drives the real
`PickaxeSwing.PreSimulation` callback at five frame rates; the old pinned lines in
`test_pickaxe_assets`, `test_r6_audit_round10`, `test_pickaxe_grip_swing`,
`test_pickaxe_combo`, `test_pickaxe_pass333_audit`, `test_pickaxe_pose_8860` and
`test_pickaxe_forge_hit` now pin the tolerant lines.
**New problems:** none; a real Play frame at contact is still owed for rows 7 and 10.

### Round 11 - In-range refusal text unchanged
**Roasted:** ran the real strike for all three refusals and checked the source format strings:
behind the swing gives `nearest seam Seam_back is behind the swing, 4.0 studs away (aim
0.00,0.00,-1.00)`; past reach gives `nearest seam Seam_far is 13.0 studs away, reach is 13
(aim 0.00,0.00,-1.00)`; in-range tier refusal gives `This seam needs a Guild pick.` on both
`HG_LastRefusal` and `BETA_Toast`; cooldown text is unchanged from round 07. No new wording
was added by the Forge refactor.
**Fixed:** none.
**Verified:** TEST ONLY. `test_round11_refusal_texts_are_unchanged` checks exact strings
headless and the source format strings.
**New problems:** the `%.1f` rounding at 13.01 noted in round 08.

### Round 12 - Locked pose and grip values untouched
**Roasted:** re-read `PickaxeClip` and `Pickaxe`. Stage 1 keys are still `strikeKey(4, 60, 0,
-45, 0)`, `strikeKey(7, -30, -40, -45, 30)`, `strikeKey(12, -30, 0, -65, 30)`; the left and
right diagonal contact rolls stay +55 / -55; root pitch cap 8, shoulder pitch cap 95, 30 fps,
20 frames, contact frame 7, contact time 7/30, pattern contact frames `{ 7, 7, 7 }`, hold
frames `{ 0, 0, 0 }`, next `{ 2, 3, 1 }`; wrist rows 0 / -15 / 10 / 16 / 0; grip lean 0 out /
45 forward and `GRIP_FROM_BUTT_M = 0.10`. `PickaxeHit` touches no rig, no `BlockyBody`, no
`AnimationConstraint`. The pass 335 edits do not touch any of these numbers.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round12_locked_pose_and_grip_values_are_untouched`.
**New problems:** none.

### Round 13 - Hit is separate from the visual pick head
**Roasted:** re-read `PhysicalMining.strike` and `nearestSeam`: neither reads `HG_Head`,
`headEnd`, `pickHead`, `Handle` or `Right Arm`; `nearestSeam` starts from `root.Position` and
the seam box, and `strike` contains no handle lower-case either. `HG_Head` lives only in
`PickaxeSwing.measure`, the proof attribute for the visual pose. The swing still samples
`PickaxeClip.sampleStrikeR6` and fires once through `state.fired`; the hit gate stays
stat-driven as the owner decided.
**Fixed:** none.
**Verified:** TEST ONLY. `test_round13_hit_is_separate_from_the_visual_pick_head`.
**New problems:** none.

### Round 14 - Client one-hit path and pattern
**Roasted:** ran the real `PickaxeClip` pattern in Luau: four clicks give stages 1, 2, 3, 1;
a second tap during an active swing is ignored with the active stage; one end per 20-frame
swing at frame 20; all three stages carry contact frame 7 at 7/30 s; a 1.0 s pause after a
swing resets the next stage to 1. Source order on the client still gates the remote inside the
contact callback with `local sent = false` / `if sent then return end` / `sent = true`, after
`swingArm(function()`, and `liveSwingRemote()` re-finds the Swing remote at contact.
**Fixed:** none.
**Verified:** TEST ONLY. `test_round14_client_one_hit_path_and_pattern` runs the real pattern
and checks the client source.
**New problems:** none.

### Round 15 - Pass 334 study numbers reproduced
**Roasted:** re-derived the pass 334 audit corrections independently in Python: raw row 7
target to seam hit distance `3.104` (`3.034` after the study's `-0.07` correction, not
`3.03`), seam hit height `3.09` raw (5.09 - 2.00) and `2.9844` in the calibrated model (not
`3.04`), vertical gap to row 7 target `2.3444`; shoulder pivot after `Rx(8) Ry(30)` sits
`0.426` ahead of the hip along facing and `0.565` up (not `0.50`), gap to the `aheadF` plane
`2.444`; max slide radius `2.592` leaves `0.863` vertical room, so the crouch needed is
`2.006` (not `2.8`) and the separation at the 1.5-stud crouch is `2.80` > `2.592`; locked
reach radius `2.247` and max slide `2.592` stay inside the `2.87` torso target plane. The
earlier pass 333/334 prediction and proof-target rows are unchanged.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round15_pass334_study_numbers_are_reproduced`.
**New problems:** the study's main text still carries its original pre-audit numbers (`3.03`,
`3.04`, `0.50`, `2.8`); the pass 334 audit section already corrects them, so the study record
is kept as written rather than overwritten.

### Round 16 - Swing pose path unchanged after the clock fix
**Roasted:** re-read the whole `PickaxeSwing` path after adding `CLOCK_EPS`: the pose is still
`PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)`, the shoulder pose still
`CFrame.Angles(rad(pitch), 0, rad(roll))` written to `Right Shoulder.C0` in the render step
after the Animator, the root pose still composes capped pitch with uncapped twist, the elbow /
wrist / twist attributes are still set each frame and cleared on release, `Transform` is never
written, and release still restores both base `C0`s and clears `visiblePose` / `rootPose`. The
only change is the `- PickaxeSwing.CLOCK_EPS` tolerance on the two clock comparisons.
**Fixed:** none (verification of the round 10 fix's scope).
**Verified:** TEST ONLY. `test_round16_swing_pose_path_is_unchanged_after_the_clock_fix`.
**New problems:** none.

### Round 17 - Old tests and headless harnesses aligned
**Roasted:** searched every script under `scripts/test` for the old contact and end lines. The
seven files that pinned them now pin the tolerant form (`test_pickaxe_assets`,
`test_r6_audit_round10`, `test_pickaxe_grip_swing`, `test_pickaxe_combo`,
`test_pickaxe_pass333_audit`, `test_pickaxe_pose_8860`, `test_pickaxe_forge_hit`); no stale
exact pin remains. `test_bare_hands` and `test_first_two_minutes_audit` load the real
`PickaxeHit` module through `PickaxeHitMod`, and `test_bare_hands` exposes `_run_luau_spec` so
pass 335 can run extra headless scenarios against the same real source without a second shim.
Focused pickaxe tests all pass with the Luau binary present.
**Fixed:** test-only pin updates in the seven old tests; added `_run_luau_spec` helper in
`test_bare_hands.py`.
**Verified:** TEST ONLY. Focused pickaxe suite passes; see round 20 counts.
**New problems:** none.

### Round 18 - Report, feed, ledger and count mirror
**Roasted:** added this report (`docs/PICKAXE-AUDIT-PASS335.md`, 20 TEST ONLY rounds); added a
`PROOF-LEDGER.md` row `pickaxe clip 8860 | 8 | Pass 335 ... | pending | TEST ONLY`; added the
pass 335 feature and not-proven rows to `projects/hidden-gems/progress.json`; refreshed the
README and feed test-count mirrors with `python3 scripts/maintain.py --write --ack-source`
after the full suite. Earlier pickaxe, movement and map reports were not overwritten.
**Fixed:** report, ledger row, feed rows and count mirrors.
**Verified:** TEST ONLY. `test_round18_report_feed_ledger_and_count_mirror`,
`proof_ledger.py --check` and `maintain.py --check` (apart from the two pre-existing failures).
**New problems:** none.

### Round 19 - Board heading keeps the claim and older headings
**Roasted:** posted the pass 335 heading with `python3 scripts/post_heading.py --from BUCK
--topic "claim holds; ..."`; the script inserts above the newest heading and reports one
heading added and 0 older headings lost. During the final rebases later chat headings (Live BETA
mining wiring, movement pass 8, pickaxe pass 4 FROM: BUFFY) landed above ours; all headings
are kept and the test finds the pass 335 FROM: BUCK heading by topic instead of assuming it
is first. `BOARD-BUFFY.md` keeps
the pass 335 Forge heading and the movement pass 6 heading; `SAVE-LOCK.md`, `BOARD-BOOFY.md`
and `plans/BOOFY-CLAIM.md` were not edited. Shared docs were rebased first so no remote line
was overwritten.
**Fixed:** board heading.
**Verified:** TEST ONLY. `test_round19_board_heading_keeps_the_claim_and_older_headings`;
`post_heading.py` output checked.
**New problems:** none.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo code and test side and TEST ONLY;
no Studio Play frame was captured from this cloud chat and no Studio work was done. The two
fixes are: `PickaxeSwing.CLOCK_EPS = 1e-6` keeps the contact callback on frame 7 and the clip
end on frame 20 across 30/60/90/120 fps (144 fps lands on its first frame at/after 7/30), and
`PickaxeHit.powerOf` clamps NaN to 1 as the pre-Forge strike clamp did. Verified by real Luau
execution of `PickaxeClip`, `PickaxeHit`, `PickaxeSwing` and headless `PhysicalMining`:
range 13 / 13.01 and explicit reach, facing 0.1 strict arc, power/level gate including tool
`Tier` over `BETA_Pick` and seam `Pick` default/clamps/strings, one hit per gap, one hit per
click and contact frame 7, refusal texts unchanged, locked pose/grip values untouched, true
reach to the seam box point, and the hit separate from the pick head. Full suite after all
edits: `Ran 2415 tests` on rebased origin/main `a676bbe4` with `FAILED (failures=23, skipped=14)`. Two failures are the long-known ones (`test_every_push_posts` older headingless pushes and `test_standing_rules` `BOARD-BOOFY.md` silence, which this pass must not touch). Twenty-one more are upstream regressions from map pass 10 (`7beb725a`) and the Round 12 close (`b8d5b427`/`06f3a4b2`): 17 map pass 4/5/7/8/9 specs, `test_deploy` src walker, `test_place_contract` bare-hands-mine, `test_project_tree` lookup names and `test_save_safety` place-only shadow. None is in pickaxe, movement or any file this pass changed; they are logged as upstream debt for their owners rather than edited from this pickaxe pass. Our focused pass 335 and count-mirror tests pass. `docs/R6-ACCEPTANCE.md` rows 7 and
10 stay OPEN; the laptop chat's real Play frames against clip 8860 remain owed, and the
prediction `~5.14 / ~-0.04 / ~6.39` stays a comparison value only, not a target.
**Fixed:** rounds 06 and 10 source fixes, round 17 test pins, round 18/19 report/feed/ledger/
board/count sync.
**Verified:** TEST ONLY. Focused pass 335 tests 20 pass; focused pickaxe suite passes with
Luau; full suite 2415 tests with 23 failures (2 known + 21 upstream map pass 10 / Round 12 close regressions) and 14 skipped; `maintain.py --check`
passes apart from the known failures; `proof_ledger.py --check` passes; `post_heading.py`
added one heading with 0 older headings lost.
**New problems:** open debt carried forward: (1) rows 7 and 10 of `docs/R6-ACCEPTANCE.md`
still need the real laptop Studio Play read of the contact pose, grip and respawn/re-equip;
(2) a fresh server's first ~0.9 s can refuse the very first swing as cooldown because
`os.clock()` starts near zero and `lastSwing[player] or 0` is used; recorded, text and code
unchanged; (3) `Config.picks` has only two tier names, so `Pick` 3+ refusals read the generic
`better pick`; (4) the contact study main text keeps its pre-audit numbers (`3.03`, `3.04`,
`0.50`, `2.8`) with the pass 334 audit corrections in the same file; (5) the reach refusal
text rounds 13.01 to `13.0` next to `reach is 13`, unchanged by rule.
