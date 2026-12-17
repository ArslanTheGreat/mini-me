# Movement audit pass 12 - 20 rounds on the pass 11 open items and fresh pose-runner faults (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. The locked movement baseline in
`docs/BASELINE-MOVEMENT.md` (walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id)
is unchanged and `python3 scripts/baseline.py verify` passes. Sprint lean, `BACKWARD_DOT`
and the gait fix `8231eeb9` values stay untouched.

## What pass 12 audited

Pass 11 landed as `67eb1ef5` (20 TEST ONLY rounds, suite 2711 tests). It left these new
problems in the pose-runner lane:
(1) `MovePoseRunner.turn` overwrites `runner.state.outYaw = runner.headingSigned`, so the
`MovePose.step` row-yaw ease in `state.yaw` is computed each runner frame and never
published; (2) `MovePoseRunner.fov`/`fovKick` are module-global, so a remote character's
`HG_PoseFov` publishes the local player's FOV sum and a remote runner tick can reset the
local FOV globals; (3) the 2 remote map pass 8 round 10 drift failures stayed outside this lane
and remote commit `1967d5dd` aligned those map specs on the pass 12 rebase; (4) carried records: single `EASE["turn"]` string-key site,
direct-caller world-axis fallback, backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`,
exact-pole roll, back diagonal `0.80 [est], midpoint`, lateral diagonal slide `0.7888`.
Fresh roasting found one more real fault: `runner.yaw` is not normalized when the capped
turn step crosses the ±180 seam, so `HG_Facing` can publish 182 for a frame before reading
-178. Pass 12 also fixes the pass 11 report round 20 skipped-number typo (290 -> 297).

No gait swing/planted value, no stride row, no sprint lean (`3` walk / `8` sprint), no
`BACKWARD_DOT` (`-0.2`), no `BURST_SPEED` and no `8231eeb9` gait fix value changed. The
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` and the fresh laptop Play pass on
current main are recorded, not changed. No Studio Play ran here.

## Fixes in the pose-runner lane

1. **FOV is local-only and published per character.** `MovePoseRunner.easeFov` now checks
   the local player before the reset branch. A remote character returns `FOV.base` and
   stores it in `state.outFov` without touching `MovePoseRunner.fov`, `fovKick` or
   `fovCharacter`. The local path keeps the pinned 0.4 s sprint ease, the 0.25 s `MovePoseRunner.fovKick`
   ease, the reset on local character change/respawn, the camera write threshold `0.05`,
   and publishes `state.outFov` in `HG_PoseFov`. A remote runner tick can no longer reset
   the local camera FOV or publish the local sum.
2. **Runner skips the duplicate row-yaw ease.** `MovePose.step` skips
   `MovePose.easeHeadingYaw` only when `input.deferYaw` is true; the runner passes
   `deferRows = true, deferYaw = true` on its existing step call. `MovePoseRunner.turn` now
   writes `runner.state.yaw = runner.headingSigned` beside `state.outYaw`, so state yaw,
   `outYaw` and published `HG_PoseYaw` agree. Direct callers still ease once with the 0.18 s
   turn ease, and one `easeHeadingYaw` call per runner frame is removed.
3. **Facing yaw is normalized across the ±180 seam.** `runner.yaw` now stores
   `(current + step + 180) % 360 - 180`, so a capped step from 178 toward -178 stores -178,
   not 182, and `HG_Facing` stays in -180 to 180 on every frame. `AlignOrientation` still
   receives the same angle in radians and the 360 deg/s capped turn is unchanged.
4. **Pass 11 report skip typo fixed.** `docs/MOVEMENT-AUDIT-PASS11.md` close-out now says
   **2711 tests, 297 skipped, 4 failures** (round 19 and round 20 agree); pass 11 keeps
   its 20 tests.

No locked baseline line, guarded token or pinned runner line moved: runner stays 735
lines, pinned lines 193/194 and 535/536 stay exact, and guarded `MovePose` lines remain
`[35, 115, 143, 149, 193, 196]`.

## Closed numbers used in pass 12

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| clip stride per cycle | walk **4.08**, sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| gait rows | reach **2.0**, stance **0.5**, lift **55** | `MovePose.GAIT` |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` |
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 11 |
| sprint lean | **3** walk / **8** sprint, owner conflict 30-35 vs 18-20 vs ~15 | `MovePose.LEAN`, `docs/SPRINT-LEAN-CONFLICT.md` |
| backward gate | `BACKWARD_DOT = -0.2` denies `Shift+S+A` / `Shift+S+D` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-PROOF-R2.md` |
| gait fix | `8231eeb9` values untouched; `BURST_SPEED = SPRINT_SPEED` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-FIX-R3.md` |
| FOV | **70 -> 78** over **0.4 s**, kick **4** / **0.25 s**; local only; remote publishes base **70** | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| heading ease / yaw ease | heading **0.12 s**, row yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pitch / roll / waist / arm open | 0 in all 8 rows | `MovePose.ANGLES` |

## Round log

### Round 01 - Tree, rebase, locked baseline, priors and counts
**Roasted:** started from pass 11 `67eb1ef5`; checked `origin/main` and local tree. Priors
`docs/MOVEMENT-AUDIT-PASS1.md` to `PASS12` records exist with 20 rounds each for passes 2
to 11. `python3 scripts/baseline.py verify` prints `BASELINE OK`. Runner is 735 lines;
pinned runner lines 193/194 and 535/536 and guarded `MovePose` lines
`[35,115,143,149,193,196]` are in place. Baseline suite before pass 12 is 2711 tests,
297 skipped, 4 failures (2 known plus 2 remote map pass 8 round 10 drift). Pass 12 adds
20 tests and is TEST ONLY; no Studio Play frame was captured here.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; prior reports intact; no Studio work.
**New problems:** none from the tree; pass 11 open items and fresh findings are audited in
rounds 02 to 17.

### Round 02 - Remote runner resets local FOV and publishes local value (fix)
**Roasted:** `MovePoseRunner.easeFov` put
`if MovePoseRunner.fovCharacter ~= character then ... fovCharacter = character end` before
the local-player check. Every remote runner tick therefore reset the shared `fov`/`fovKick`
to 70/0 and set `fovCharacter` to the remote character; the next local tick reset the
local camera FOV to 70 even mid-sprint, and `publish` wrote the local FOV sum on every
remote character's `HG_PoseFov`. Fix: check local player first, return and store
`MovePose.FOV.base` in `state.outFov` for remote characters without touching the global
FOV state, and run the reset only on the local character path. A local character still
resets on change/respawn.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (local-first FOV
check; remote returns/stores base; local reset unchanged).
**Verified:** TEST ONLY. `test_movement_pass12.py` round 02 checks source order and models
remote-then-local order leaving local FOV at its eased value; pass 1 round 16, R6 audit
round 2 and pass 11 tests pass; `baseline.py verify` OK; runner 735 lines.
**New problems:** none new; remote `HG_PoseFov` now records base 70 instead of local FOV;
the proof contract should read it as local-only.

### Round 03 - Local FOV ease, 0.25 s kick, reset and publish sum (verify)
**Roasted:** re-checked the local FOV path after the round 02 reorder: sprint still eases
70 -> 78 over 0.4 s, `fovKick` still eases 4 degrees over 0.25 s from
`HG_SprintBurst`, reset on local character change sets `fov = base`, `fovKick = 0`, the
camera writes only when the difference exceeds `0.05`, and `state.outFov = shown` is what
`HG_PoseFov` publishes with a base fallback. A missing camera returns the current local
sum and stores it in `state.outFov`.
**Fixed:** none beyond round 02; FOV values unchanged.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 03 checks source pins, models the
0.4 s/0.25 s eases and the remote base value; pass 1 round 16 and pass 11 FOV tests pass;
`baseline.py verify` OK.
**New problems:** local camera FOV with no camera stays on the last global sum; recorded
minor, no change.

### Round 04 - Runner row-yaw ease is deferred and state.yaw mirrors outYaw (fix)
**Roasted:** pass 11 left `state.yaw` easing each runner frame in `MovePose.step` and then
`MovePoseRunner.turn` overwriting `state.outYaw = runner.headingSigned`; the computed
0.18 s row ease (for 0 -> 90 at 1/60 s, about 17.3 degrees) was never published, while
`state.yaw` held a different value from `outYaw`. Fix: `MovePose.step` guards the
`easeHeadingYaw` call with `if not input.deferYaw then`, the runner adds
`deferYaw = true` beside `deferRows = true` on its existing step call, and `turn` writes
`runner.state.yaw = runner.headingSigned` beside `state.outYaw`. Direct callers without
`deferYaw` still ease once with the 0.18 s turn ease; published values are unchanged. The
pass 11 normalization (real Luau `170 -> -170` read 190 and `180 -> -45` read 315 before
pass 11, now -170 and -45) stays intact in `easeHeadingYaw`.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (deferYaw guard) and
`projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (deferYaw flag plus
`state.yaw = headingSigned`).
**Verified:** TEST ONLY. `test_movement_pass12.py` round 04 checks the guard, flag and
mirror; pass 9/10/11 yaw tests pass; direct-caller model still eases; `baseline.py verify`
OK; guarded `MovePose` lines `[35,115,143,149,193,196]` unchanged; runner 735 lines.
**New problems:** no duplicate runner row-yaw ease remains; direct callers keep the
documented world-axis fallback.

### Round 05 - Facing yaw crosses the ±180 seam without reading 182 (fix)
**Roasted:** `runner.yaw = current + step` was not normalized. With the root facing 178
or -178 and a 360 deg/s target across the seam, `current + step` can read 182 (or -182)
for one frame; `HG_Facing` publishes `math.floor(yaw * 10 + 0.5) / 10`, so a proof read can
show 182.0 outside -180 to 180 while the next frame reads -178.0. Fix:
`runner.yaw = (current + step + 180) % 360 - 180`. The capped 360 deg/s step, `AlignOrientation`
target and all camera-row values are unchanged; only the stored and published facing is
normalized.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (normalize
`runner.yaw` on the turn step).
**Verified:** TEST ONLY. `test_movement_pass12.py` round 05 models 178 -> -178 with a
4-degree step and checks source normalization and `HG_Facing` range; pass 3 to 11 turn
tests pass; `baseline.py verify` OK; runner 735 lines.
**New problems:** none new for facing normalization; `runner.yaw` still resets to 0 when
stopped (existing stop contract), recorded in round 10.

### Round 06 - Negative half-way attribute rounding bias (fresh problem, logged)
**Roasted:** proof attributes use `math.floor(value * 10 + 0.5) / 10`. Negative ties round
toward positive: `-45.05` publishes `-45.0`, while `+45.05` publishes `45.1`. The same
formula is used for `HG_PoseYaw`, `HG_Facing`, `HG_PoseLean`, `HG_PoseBank`,
`HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseSpeed`, `HG_PoseTrueSpeed`, `HG_PoseFov`,
`HG_PoseTurnBank`, `HG_PoseStride`, `HG_PoseTuck` and `HG_ClipSpeed`. This is a one-tick
rounding bias, not a movement fault; changing the proof formula would touch many pinned
attribute readers and is not done here.
**Fixed:** none; fresh problem logged.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 06 models the asymmetric tie and
checks the source still uses the recorded formula; `baseline.py verify` OK.
**New problems:** signed half-way rounding bias on proof attributes; decide separately
whether a symmetric rounding helper is worth the proof-contract churn.

### Round 07 - Single `EASE["turn"]` string key and guarded lines unchanged (carry)
**Roasted:** re-checked the baseline guard regex
`turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection`.
The heading ease still has one `MovePose.EASE["turn"]` site inside
`MovePose.easeHeadingYaw`; the new `deferYaw` guard adds no guarded token. Guarded
`MovePose` lines stay `[35,115,143,149,193,196]`; hashes match the baseline note.
**Fixed:** none; carry recorded.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 07 checks one string-key site,
guarded line numbers and `baseline.py verify` OK.
**New problems:** one string-key site remains by the locked baseline guard; carried.

### Round 08 - Direct-caller world-axis fallback still eases once (carry)
**Roasted:** with invalid input headings (`nil`, `"bogus"`, `""`), `MovePose.step` still
runs the world-axis `directionOf`/`turnToward` fallback and eases `state.yaw` once. With a
valid `input.heading` and no `deferYaw`, it eases once via `easeHeadingYaw`; with
`deferYaw = true` it skips that ease and leaves the row to the runner. Pass 9/10 tests
still pin the direct-caller phrase inside the guarded block.
**Fixed:** none beyond round 04; fallback by design.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 08 models invalid headings and
direct valid headings; pass 9/10 tests pass; `baseline.py verify` OK.
**New problems:** direct callers with a camera still need `input.heading`; carried design
note.

### Round 09 - Backpedal `HG_PoseYaw ±180` vs `HG_Facing 0` stays semantic (carry)
**Roasted:** re-checked back `S` under level 0/90, vertical and nil cameras: heading row
`back`, `backward` true, `turn_body` false, target camera facing, `HG_Facing` 0 under level
0, `HG_PoseYaw`/`outYaw` ±180. Stride stays 0.75 -> 3.06 walk / 3.765 sprint; walkReverse
still negates `WalkAnim`/`RunAnim` speed; the locked baseline passes.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 09 checks rows, stride values,
walkReverse and the back-reversal note; pass 3 to 11 tests pass; `baseline.py verify` OK.
**New problems:** semantic split remains a reader note; no change.

### Round 10 - Stop-frame yaw reset and proof facing (record)
**Roasted:** when the stick is released, `MovePoseRunner.turn` sets `headingSigned = 0`
and writes `state.outYaw = 0`, so `HG_PoseYaw` returns to 0 on the stop frame while
`runner.yaw` keeps the body facing; `HG_Facing` keeps the body facing. This is the pass
7/8/9 camera-relative proof contract, now with normalized `runner.yaw` from round 05; it
is recorded, not changed.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 10 checks the stop branch source
and the two attribute meanings; `baseline.py verify` OK.
**New problems:** stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing` holds facing;
recorded for a future proof reader.

### Round 11 - Back diagonal `0.80 [est], midpoint` unchanged (carry)
**Roasted:** `backLeft` and `backRight` stay 0.80 `[est], midpoint`; stride 3.264 walk /
4.016 sprint; contact separation 1.632 / 2.008. `plans/CLIP-SPEC-v2.md` still tags both
rows `[est], midpoint`; the first Play back diagonal read `3.41` vs `1.632` is in the gait
overlap lane, not changed here.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 11 checks rows, stride/separation
and the CLIP-SPEC tag; `baseline.py verify` OK.
**New problems:** back diagonal 0.80 still needs one real Play stride read on current main.

### Round 12 - Lateral slide 0.7888 and hip writer untouched (carry)
**Roasted:** lateral diagonal slide stays 0.7888 of diagonal speed; rigid R6 has only X
hip joints and the X-only hip writer cannot remove lateral slip without a second sideways
joint writer. Pass 12 changes no `MoveStride.luau`, no hip writer and no gait table; the
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` lane is untouched. `MovePose` has
no `MoveStride` or `Camera` code.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 12 checks the 0.7888 record and
source boundaries; `baseline.py verify` OK.
**New problems:** lateral slide 0.7888 remains an owner/gait-lane record.

### Round 13 - Exact-pole camera roll coupling stays inherent (carry)
**Roasted:** at the exact pole (vertical camera), `flatYaw` reads the screen-up axis and a 45 degree
camera roll rotates the flat heading by 45 degrees; yaw and roll are one degree of freedom
there. The round 05 facing normalization does not touch `flatYaw`; the helper still sits
after the last guarded line and its forward declaration stays at line 36.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 13 checks roll changes the flat
yaw at the pole and the helper is present; pass 8 to 11 tests pass; `baseline.py verify` OK.
**New problems:** exact-pole roll stays inherent yaw/roll coupling; carried.

### Round 14 - Camera rows, proof attributes and publish order (verify)
**Roasted:** re-checked all 8 stick directions under 11 camera poses: rows converge to
`0, 45, 90, 135, 180, -135, -90, -45`; `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` are
written after `turn` and `walkReverse`; `publish` writes `HG_PoseDirection`, `HG_PoseYaw`,
`HG_PoseLean`, `HG_PoseBank`, `HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseStride`,
`HG_PoseSpeed`, `HG_PoseTrueSpeed`, `HG_PoseSprint`, `HG_PoseFov`; `publishFeel` writes
`HG_PoseTurnBank`, `HG_StepLift`, `HG_PoseLift`, `HG_PoseSide`. `HG_PoseFov` now reads
`state.outFov` (local sum or remote base).
**Fixed:** none beyond rounds 02/04/05; order verified.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 14 models 11 poses x 8 sticks and
checks every attribute write and publish order; `baseline.py verify` OK.
**New problems:** fresh Play on current main after pass 12 is still owed for the proof
attributes; laptop Play on current main is running outside this chat.

### Round 15 - Gait fix `8231eeb9`, owner calls and Play record untouched
**Roasted:** re-checked the off-limits values: `MovePose.STRIDE` 4.08/5.02, `GAIT`
reach 2.0 / stance 0.5 / lift 55, `ANGLES` rows unchanged; `MoveStride.luau` untouched;
`PlayerMoves` `BURST_SPEED = SPRINT_SPEED`, `BURST_HOLD = 0.20`, `BACKWARD_DOT = -0.2`;
`MovePose.LEAN` walk 3 / sprint 8. The remote gait fix `8231eeb9` values are not changed;
chat `c33e6298-43e0-4b66-aace-c74a198c9213` overlap is recorded. A fresh laptop Play pass
is running on current main; no frame was captured from this cloud chat.
**Fixed:** none in gait or owner calls; record only.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 15 checks the gait/lean/burst/
backward values and report record; `baseline.py verify` OK.
**New problems:** sprint lean 30-35 vs 18-20 vs ~15 and `Shift+S+A`/`Shift+S+D` denied by
`BACKWARD_DOT = -0.2` stay owner calls; fresh Play owed.

### Round 16 - Pass 11 report round 20 skip count typo fixed (doc fix)
**Roasted:** `docs/MOVEMENT-AUDIT-PASS11.md` round 19 said **2711 tests, 297 skipped, 4
failures** while round 20 still said **2711 tests, 290 skipped, 4 failures** because the
last pass 11 count update only replaced single-line matches. Fix: round 20 now reads
**2711 tests, 297 skipped, 4 failures**. Historical pass 11 counts stay 2711; pass 11
keeps 20 tests.
**Fixed:** `docs/MOVEMENT-AUDIT-PASS11.md` (round 20 skipped number 290 -> 297).
**Verified:** TEST ONLY. `test_movement_pass12.py` round 16 checks both round lines agree;
`test_movement_pass11.py` 20 tests pass; `baseline.py verify` OK.
**New problems:** none; pass 11 report now agrees with its round 19.

### Round 17 - Stale prior pin updated, prior tests hold, runner pins kept
**Roasted:** the round 02/03 FOV publish change made one pass 11 exact pin stale: pass 11
round 07 checked the old global `HG_PoseFov` expression
`((MovePoseRunner.fov or ...) + ...)`; it now checks the `state.outFov` publish line. No
other prior pin changed: pass 1 round 16, R6 audit round 2, `test_move_pose_runner`, pass
3 to 10 still pass; pass 8/9/10/11 have 20 tests each; runner 735 lines with pinned lines
193/194 and 535/536; the two-argument `publish(runner.character, runner.state)` call is
kept.
**Fixed:** one stale exact pin in `scripts/test/test_movement_pass11.py` round 07; no
other prior test touched.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 17 checks the updated pin, prior
test counts and runner pins; 179 prior movement tests pass; `baseline.py verify` OK.
**New problems:** none.

### Round 18 - Docs, report, feed, queue, board heading and move doc
**Roasted:** appended the pass 12 section to `docs/MOVE-POSE.md` (local-only FOV reset and
publish, deferred runner row-yaw ease, seam-normalized facing, rounding-bias note); added
this `docs/MOVEMENT-AUDIT-PASS12.md` (20 TEST ONLY rounds) and
`scripts/test/test_movement_pass12.py` (20 tests); added pass 12 feature and not-proven
entries in `projects/hidden-gems/progress.json`, a DONE row in `plans/QUEUE-REPO.md`, and
posted the `BOARD-BUFFY.md` heading through
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 12: ..."`
(topic starts with `claim holds;`, claim in `plans/BOOFY-CLAIM.md`). No off-limits file
touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files and parked
chibis/mine files are untouched.
**Fixed:** docs, report, feed, queue, board heading, move doc; count mirror through
`maintain.py` in round 19.
**Verified:** TEST ONLY. `test_movement_pass12.py` round 18 checks docs/feed/queue/board
entries and `baseline.py verify` OK.
**New problems:** none beyond carried records.

### Round 19 - Count mirror and full suite on the rebased tree
**Roasted:** ran the full default workspace suite (no `.tools`) after the pass 12 edits
on the rebased tree: **2789 tests, 297 skipped, 2 failures** — the 2 known pre-existing
(`test_every_push_posts`, `test_standing_rules`) outside the movement lane; remote
`1967d5dd` aligned the map specs on the rebase and closed the 2 map pass 8 round 10 drift
failures, and remote `66d4d262` map pass 12 repo adds 38 tests; no pass 12 test fails. Refreshed README/feed mirror with `python3
scripts/maintain.py --write --ack-source --tests 2789`; `maintain.py --check --tests
2789` passes. 20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests and 20
pass 8 tests pass; baseline OK.
**Fixed:** count mirror and feed source acknowledgement via `maintain.py`.
**Verified:** TEST ONLY. Full suite counts recorded; `maintain.py --check --tests 2789`
passes; `baseline.py verify` OK; no Studio Play claim.
**New problems:** the 2 known pre-existing failures stay outside this lane; remote
`1967d5dd` closed the 2 map pass 8 round 10 drift failures; pass 12 adds no failures.

### Round 20 - Close-out, open debt and next items
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no
Studio work, no save, no publish, no new Studio Play frame was captured here. Pass 12
fixed real lane problems: local-only FOV reset/publish (rounds 02/03), deferred runner
row-yaw ease with `state.yaw` mirror (round 04), seam-normalized `runner.yaw` for
`HG_Facing` (round 05), and the pass 11 report skipped-number typo (round 16). Re-checked
and recorded: single `EASE["turn"]` string key, direct-caller world-axis fallback,
backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`, back diagonal `0.80 [est], midpoint`,
lateral diagonal slide `0.7888`, exact-pole roll, stop-frame yaw reset, negative rounding
tie bias, gait fix `8231eeb9` untouched. Owner calls stay unchanged: sprint lean 30-35 vs
18-20 vs ~15; `BACKWARD_DOT = -0.2` denies `Shift+S+A`/`Shift+S+D` while shot 07 expects
sprint. Locked baseline walk 18, sprint 26, turn, walkReverse, rigidity and walk clip id
unchanged (`BASELINE OK`); runner 735 lines with pinned lines 193/194 and 535/536 kept.
Full suite on the rebased tree in the default workspace (no `.tools`): **2789 tests, 297
skipped, 2 failures** (2 known pre-existing; remote `1967d5dd` fixed the map drift and
`66d4d262` adds 38 map repo tests); no pass 12 failure. All 20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests and 20
pass 8 tests pass; count mirror 2789.
**Fixed:** rounds 02/03 FOV local-only fix, round 04 deferYaw/state.yaw mirror, round 05
facing normalization, round 16 pass 11 report typo, round 17 stale pin, round 18 docs/feed/
queue/board, round 19 count mirror.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass12.py` 20 pass; pass 11, pass 10,
pass 9 and pass 8 20 pass each; `maintain.py --check --tests 2789` passes; prior pass 1 to
11 reports intact; `post_heading.py` added one heading with 0 older headings lost; no
Studio Play claim.
**New problems:** (1) fresh Play on current main after pass 12 is owed for proof
attributes, rotated camera, back, back diagonal and gait rows; laptop Play on current main
is running outside this chat; (2) stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing`
holds facing; (3) signed half-way proof rounding bias on negative values; (4) single
`EASE["turn"]` string-key site remains by guarded baseline; (5) direct callers with a
camera still need `input.heading`; (6) backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`
semantic split; (7) back diagonal `0.80 [est], midpoint` needs one Play stride read;
(8) lateral diagonal slide `0.7888` cannot be locked by the X-only hip writer; (9)
exact pole camera roll stays inherent yaw/roll coupling; (10) sprint lean 30-35 vs 18-20
vs ~15 stays owner call; (11) `Shift+S+A`/`Shift+S+D` denied by `BACKWARD_DOT = -0.2` vs
runbook shot 07 stays owner call; (12) gait overlap chat
`c33e6298-43e0-4b66-aace-c74a198c9213` and gait fix `8231eeb9` values untouched; (13)
local no-camera FOV stays on last global sum; (14) remote `HG_PoseFov` publishes base 70
(local-only contract); (15) cold `.tools` Luau/lint was not installed in this pass, so CPU
and lint remain pass 11 cloud-host/earlier records; (16) 2 known pre-existing failures stay
outside this lane; remote `1967d5dd` closed the 2 remote map pass 8 round 10 drift failures
on the rebase; (17) carried
open records: planted 0.70, separation 2.04/2.51, sole 1.03 ±0.15, sprint 26 for 8 s,
stride pop 0.255/0.314, back diagonal 0.80, lateral 0.7888.
