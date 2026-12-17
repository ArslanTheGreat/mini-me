# Pickaxe chop audit pass 337 - 20 rounds on the pass 336 open problems (TEST ONLY)

Owner: pickaxe stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. Every round is **TEST ONLY**: no place save, no publish, no lock and
no Studio edit. No Studio Play ran in this chat and no Play claim is made. The separate laptop
Play pass runs on gait and pose; this pass stays repo-side and leaves movement,
`RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibi/mine work and Studio files
untouched. `docs/R6-ACCEPTANCE.md` rows 7 and 10 stay OPEN.

Started from the pass 336 new problems:
1. `MiningService.onPrompt` checks `profile.pick` while `PhysicalMining.strike` checks the
   equipped tool tier through `PickaxeHit.powerMeets` (owner call; the gate rule is not changed).
2. `Config.picks` duplicated six `PickaxeLadder` names.
3. Reach refusal printed two decimals, so a refused seam inside 13.005 could read `13.00`
   beside `reach is 13`.
4. 39 map specs fail under `.tools/luau` (not this stream; the map spec fix chat owns it).
5. Map pass 12 mirror was corrected to 2691 at `bef2a909`.

Files: `docs/PICKAXE-AUDIT-PASS337.md` and
`scripts/test/test_pickaxe_pass337.py` (20 tests). Three real fixes landed with the smallest honest
source or test change: `Config.picks` tiers
3-8 now come from `PickaxeLadder.rows`; the prompt path normalizes the `Pick` requirement the
same way the strike path does and uses the same names and article rule without changing the
owner-call gate; and the reach refusal adds decimals only when two decimals would round down to
the reach. Passes 335 and 337 code were re-verified by test.

## Round log

### Round 01 - Tree, rebase, scope and baseline
**Roasted:** fetched and rebased first; branch was already at `origin/main` `bef2a909` (map pass
12 and pass 336 on main) with no local changes. A `luau` binary is in
`.tools/luau`, so real Luau specs execute. Baseline full suite: `Ran 2691 tests` in 254.925 s,
`FAILED (failures=41, skipped=14)` (41 failures): the two named failures (`test_every_push_posts`,
`test_standing_rules`) and 39 map specs that fail under Luau; none is a pickaxe test.
**Fixed:** none in this round.
**Verified:** TEST ONLY. No Studio Play; rows 7 and 10 stay OPEN.
**New problems:** none from the tree; the two named failures and 39 map specs are recorded and
left to their owners.

### Round 02 - Pass 335 swing clock frame 7 re-verified
**Roasted:** ran the real `PickaxeSwing` + `PickaxeClip` harness at 30, 60, 90, 120 and 144 fps.
Contact fires once on the first tick at/after frame 7 (`7/14/21/28/34`), the swing ends on frame
20 (`20/40/60/80/96`), `HG_ImpactFrame` is 7 and `HG_SwingDone` is true. `CLOCK_EPS` is still
`1e-6`.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round02_pass335_swing_clock_frame7_reverified` runs real Luau.
**New problems:** none.

### Round 03 - Pass 335 NaN clamp and level gate re-verified
**Roasted:** ran real `PickaxeHit`: NaN, zero, negative and garbage power clamp to 1; string
`"3.9"` and float `3.9` floor to 3; NaN pick meets tier 1 and fails tier 2; every tier 1-8 meets
itself and fails the next tier. The old `not (n >= 1)` clamp is in place.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round03_pass335_nan_clamp_and_power_gate_reverified` runs real
Luau.
**New problems:** none.

### Round 04 - Pass 337 face aim and hit flash off re-verified
**Roasted:** ran real `PickaxeSwing.flatAimYaw`/`faceAim`: forward aim yaw 0, right -90, left
90, back 180, vertical nil, nil aim nil; `faceAim` on a diagonal aim sets `HG_SwingFaceYaw` -45
and moves `HG_Turn`, and refuses vertical/nil. Ran real `PickaxeJuice`: `CONFIG.flash == false`
(source `flash = false`), `on("flash") == false`, `on("chips") == true`, enabled true and the clip
window callable.
**Fixed:** none (verification; contact pose and bloom files untouched).
**Verified:** TEST ONLY. `test_round04_pass337_face_aim_and_flash_off_reverified` runs real
Luau.
**New problems:** none.

### Round 05 - PickaxeHit reach, facing and level gate re-verified
**Roasted:** real `PickaxeHit` check: reach 13 lands, 13.0001 and 13.01 refuse, zero distance
lands; facing 0.1 refuses and 0.1000001 accepts; explicit reach `"25"` and 20 are read; garbage
distance and nil facing refuse; `canHit` reports range before power and hit at the edge; contact
frame 7 and `7/30` s.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round05_pickaxe_hit_reach_facing_level_gate_reverified`.
**New problems:** none.

### Round 06 - Fresh-server first swing re-verified
**Roasted:** real headless `PhysicalMining.strike`: a fresh player at clock 0.02 lands the
first swing (`MineStr` 1, no refusal); a click at 0.22 is refused `0.70 s of 0.90 s left`; clock
0 first swing lands and still arms the cooldown (`0.85 s of 0.90 s left` at 0.05). The nil-safe
gate `if last and now - last < tool.gap then` is intact.
**Fixed:** none (verification of pass 336 round 03).
**Verified:** TEST ONLY. `test_round06_fresh_server_first_swing_reverified`.
**New problems:** none.

### Round 07 - Config.picks derived from PickaxeLadder (fix)
**Roasted:** `Config.picks` repeated six ladder names as string literals. Replaced them with a
loop over `PickaxeLadder.rows` for tiers 3-8, keeping `Starter pick` and `Guild pick` for the
first two. Real Luau `Config` + `PickaxeLadder`: eight names, tiers 3-8 equal the ladder row
names, tier 9 nil. The six literals are gone from `Config.luau`.
**Fixed:** `projects/hidden-gems-beta/src/shared/Config.luau` derives `Config.picks` from the
ladder.
**Verified:** TEST ONLY. `test_round07_config_picks_derived_from_ladder_fix` loads real `Config`
and `PickaxeLadder`; pass 336 source pins were aligned.
**New problems:** none; the pass 336 duplication problem is closed.

### Round 08 - Tier refusal names and articles re-verified
**Roasted:** real headless strike across tiers: Copper `a Copper Pickaxe`, Iron `an Iron
Pickaxe`, Gold `a Gold Pickaxe`, Crystal `a Crystal Pickaxe`, Obsidian `an Obsidian Pickaxe`,
Uranium `a Uranium Pickaxe`, tier 2 `a Guild pick`, tier 9 generic `a better pick`; refusal and
toast agree and the seam stays untouched; a gold tier-5 pick lands one hit on a Pick 5 seam.
**Fixed:** none (verification of pass 336 names and article rule after the Config derivation).
**Verified:** TEST ONLY. `test_round08_tier_refusal_names_and_articles_reverified`.
**New problems:** none.

### Round 09 - Prompt refusal text agrees with strike (fix)
**Roasted:** `MiningService.onPrompt` formatted its toast from the raw `Pick` attribute, while
`PhysicalMining.strike` normalized it first; fractional or string attributes could name a
different pick or fall through to `better pick` on the prompt side. The prompt now normalizes
with `tonumber`, `not (need >= 1)` and `math.max(1, math.floor(need))`, uses the same
`Config.picks[need]` and Iron/Obsidian `an` article rule, and the fallback `better pick`. The
gate rule is deliberately not changed: it still checks `(profile.pick or 1) < need` and does
not require `PickaxeHit`.
**Fixed:** `projects/hidden-gems-beta/src/server/MiningService.luau` prompt normalization and
shared text rule.
**Verified:** TEST ONLY. `test_round09_prompt_refusal_text_agreement_fix` pins both source
paths and the unchanged gate line.
**New problems:** the gate mismatch remains the owner call (round 19).

### Round 10 - Prompt requirement normalization matches strike (fix)
**Roasted:** real headless strike checks for malformed requirements: `Pick` 3.9 and `"3.9"`
normalize to 3 and say `This seam needs a Copper Pickaxe.`; `Pick` 0, -2 and NaN fall back to
1 and land. The prompt side runs the same normalization on the same attribute, so both paths
agree on the requirement number used for the refusal text without choosing which gate wins.
**Fixed:** source from round 09; normalization order matches `PhysicalMining.strike`.
**Verified:** TEST ONLY. `test_round10_prompt_need_normalization_matches_strike_fix`.
**New problems:** none beyond the recorded owner call.

### Round 11 - Reach refusal precision adds decimals only when needed (fix)
**Roasted:** pass 336 changed reach refusal to `%.2f`; that fixed `13.01` but a refused seam at
`13.004` rounded down to `is 13.00 studs away, reach is 13`, which reads as in range. The
refusal now starts at two decimals and adds decimals only while the printed number is not above
reach. Real headless check: `13.01` reads `13.01`, `13.256` reads `13.26`, `13.004` reads
`13.004`, `13.0004` reads `13.0004`, and a seam at exactly `13.00` still lands. The behind-swing
text stays `%.1f`.
**Fixed:** `projects/hidden-gems-beta/src/server/PhysicalMining.luau` adaptive reach format.
**Verified:** TEST ONLY. `test_round11_reach_precision_adaptive_fix`; pass 335/336 source pins
aligned.
**New problems:** a seam within 1e-9 of reach can still print at the nine-decimal cap; far below
gameplay precision.

### Round 12 - Refusal texts and seam state regression
**Roasted:** re-checked the unchanged behind-swing line (`nearest seam Seam_back337 is behind
the swing, 4.0 studs away (aim 0.00,0.00,-1.00)`), the Gold Pickaxe refusal leaving the seam
and the player's hit clocks untouched, a same-clock landing after the requirement drops, and the
normal cooldown text `0.80 s of 0.90 s left` after a fresh-clock landed swing.
**Fixed:** none (regression guard).
**Verified:** TEST ONLY. `test_round12_refusal_texts_and_seam_state_regression`.
**New problems:** none.

### Round 13 - Locked pose, grip and scope untouched
**Roasted:** re-read `PickaxeClip` and `Pickaxe`: stage keys, diagonal rolls, root cap 8, pitch
cap 95, 30 fps, 20 frames, contact frame 7 and 7/30 s, pattern frames/hold/next, wrist rows,
locked grip 0 out / 45 forward and `GRIP_FROM_BUTT_M = 0.10` are unchanged. The hit source reads
no `HG_Head`, `headEnd` or `pickHead`; the swing source names no `MovePose`, and the mining
source names no `MoveStride`.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY. `test_round13_locked_pose_grip_and_scope_untouched`.
**New problems:** none.

### Round 14 - Old pins aligned for this pass
**Roasted:** updated the old source pins for the two changed lines: pass 335's reach format pin
and pass 336's Config.picks literal check and reach pin now match the derived list and adaptive
format. The kept source pins for `This seam needs a %s.`, the nil-safe cooldown and the pass 7
round 7 pin still match.
**Fixed:** `scripts/test/test_pickaxe_pass335.py` and `scripts/test/test_pickaxe_pass336.py`
source pins aligned.
**Verified:** TEST ONLY. `test_round14_old_pins_aligned`; focused pass 335/336 tests pass.
**New problems:** none.

### Round 15 - One hit per click and hit clocks
**Roasted:** real headless strike: click 1 lands, sets `MineStr` 1 and writes the player's
`Mine_HitWall` and `Mine_SwingAt`; a same-clock click in the gap is refused, adds no hit and
leaves both clocks unchanged; a click at the 0.90 s gap lands `MineStr` 2. One click is one hit.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round15_one_hit_per_click_and_shared_seam_count`.
**New problems:** none.

### Round 16 - Report, feed, ledger, blocker and count mirror
**Roasted:** added this report (20 TEST ONLY rounds), a pass 337 feature and not-proven line in
`projects/hidden-gems/progress.json`, a `PROOF-LEDGER.md` row `pickaxe clip 8860 | 10 | Pass 337
... | pending | TEST ONLY`, a pass 337 blocker section and refreshed the README/feed count
mirror with `scripts/maintain.py --write --ack-source --tests 2889`. Older pass 336, 335, 337
contact and map records were not overwritten.
**Fixed:** report, feed, ledger, blocker and count mirror.
**Verified:** TEST ONLY. `test_round16_report_feed_ledger_blocker_and_mirror`,
`proof_ledger.py --check` and `maintain.py --check --tests 2889`.
**New problems:** none.

### Round 17 - Board heading keeps the claim and older headings
**Roasted:** posted the pass 337 heading through `scripts/post_heading.py --from BUCK --topic
"claim holds; ..."`; it adds one heading and loses no older heading. The pass 337 contact
heading, pass 336 audit heading and movement pass 6 heading remain; `SAVE-LOCK.md`,
`BOARD-BOOFY.md` and `plans/BOOFY-CLAIM.md` were not edited.
**Fixed:** board heading.
**Verified:** TEST ONLY. `test_round17_board_heading_claims_and_older_headings`.
**New problems:** none.

### Round 18 - Contact study and acceptance rows stay open
**Roasted:** re-checked the contact study main text still carries the pass 334 corrections
(`3.10` raw / `3.03` corrected, `3.09` proof / `2.984` model, `0.426` ahead / `0.565` up,
`2.444`, `2.01`, `2.80`) and the pass 337 contact section. `docs/R6-ACCEPTANCE.md` still records
6 PASS and 4 OPEN (rows 2, 4, 7, 10); rows 7 and 10 remain OPEN.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round18_contact_study_and_acceptance_rows_stay_open`.
**New problems:** none.

### Round 19 - Gate rule preserved and owner call recorded
**Roasted:** did not change which tier gate is authoritative: `MiningService` still uses
`if (profile.pick or 1) < need then`, and `PhysicalMining.strike` still uses
`if not PickaxeHit.powerMeets(tierPick, need) then`. Recorded the owner call in this report,
the feed feature and not-proven line, and the blocker section: the prompt checks saved
`profile.pick`, the strike checks the equipped tool tier; the owner must pick which gate wins.
**Fixed:** none (recorded decision boundary).
**Verified:** TEST ONLY. `test_round19_gate_rule_preserved_and_owner_call_recorded`.
**New problems:** the gate mismatch stays open as the owner call; the prompt runtime function
is local and not exported, so its behavior is covered by source pins and shared normalization
checks rather than a direct headless call.

### Round 20 - Close-out, full suite and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo-side and TEST ONLY; no Studio Play
ran here. During the pass origin/main moved 40 commits (movement pass 11/12/13, pickaxe pass 8, map
pass 12 redo/13, map spec alignment `1967d5dd`, map test drift fixes `c7348dc3` and state/handoff
board entries); the work was finally rebased onto `90a1067c` keeping both sides on shared docs.
`1967d5dd` fixed 37 of the 39 map spec failures seen in the baseline and `c7348dc3` fixed the
last two (`test_map_pass6_round19` and `test_map_pass7_round2`). Three real fixes: `Config.picks` derives tiers 3-8 from `PickaxeLadder.rows` (round
07); `MiningService.onPrompt` normalizes the requirement like `PhysicalMining.strike` and
shares the names/article rule without changing the gate rule (rounds 09/10); reach refusal adds
decimals only when two decimals would round down to reach, so `13.004` reads `13.004` (round
11). Focused pass 337 tests: 20 pass. Full suite on the `90a1067c` tree after the count mirror:
`Ran 2889 tests in 137.024s` with `FAILED (failures=13, skipped=14)`: the two named pre-existing
failures (`test_every_push_posts`, `test_standing_rules`), ten stale map specs under `.tools/luau`
carried on main by map pass 13 (`test_map_pass4_round10` 2, `test_map_pass6_round19` 2,
`test_map_pass6_round20` 2, `test_map_pass7_round19` 2, `test_map_pass7_round2` 2; listed in
`docs/MAP-AUDIT-PASS13.md` as outside pass 13), and `test_movement_pass13` round 19 because its
movement report pins 2809 while the suite now holds 2889. Movement pass 12 round 19 now keeps a
historical 2789 record and passes. The 39 baseline map spec failures are fixed on main
(`1967d5dd` and `c7348dc3`), and no pickaxe or pass 337 test fails. Rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN; the laptop Play pass owns the
real gait/pose frames. The prediction `~5.14 / ~-0.04 / ~6.39` stays a comparison value only,
and pass 337's stock-rig model stays beside it.
**Fixed:** rounds 07, 09/10 and 11 source fixes; round 14 test pins; rounds 16/17
report/feed/ledger/blocker/board/count sync.
**Verified:** TEST ONLY. Focused pass 337: 20 pass; focused pass 335/336/pass 7 pins pass;
full suite on `90a1067c`: 2889 tests in 137.024s with 13 failures (test_every_push_posts,
test_standing_rules, ten stale map specs under Luau, and movement pass 13 round 19 count pin; 39
baseline map failures fixed by `1967d5dd` and `c7348dc3`) and 14 skipped; focused pass
337/335/336, count_mirror, `maintain.py --check --tests 2889` and `proof_ledger.py --check` pass;
`post_heading.py` added one heading with 0 older headings lost.
**New problems:** open debt: (1) rows 7 and 10 of `docs/R6-ACCEPTANCE.md` still need the real
laptop Studio Play read; (2) the prompt vs strike tier gate mismatch remains the owner call
(`profile.pick` vs equipped tool tier through `PickaxeHit.powerMeets`); (3) all 39 baseline map
spec failures were fixed on main during this pass (`1967d5dd` fixed 37, `c7348dc3` fixed the last
two), but map pass 13 on final main carries ten stale map specs under `.tools/luau` (pass 4
round 10 x2, pass 6 round 19 x2, pass 6 round 20 x2, pass 7 round 19 x2, pass 7 round 2 x2); the
map spec fix chat owns them; (4) `test_movement_pass13` round 19 pins the current count in
`docs/MOVEMENT-AUDIT-PASS13.md` and fails when another pass adds tests; movement pass 12 round 19
now keeps historical 2789 and passes; movement docs were left untouched for scope; (5)
MiningService.onPrompt is local, so prompt refusal behavior is
checked by source pins and the shared normalization, not by a direct runtime call; (6) reach
refusal caps its extra decimals at nine.

Mirror resync after pickaxe pass 9 and the HL/LM parity tests: the suite and mirror held `Ran 2996 tests` at pass 9 closure and `Ran 3072 tests` when pickaxe pass 10 began; the live mirror moves as other streams add tests.
