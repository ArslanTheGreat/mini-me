# Movement audit pass 13 - 20 rounds on the pass 12 open items and fresh pose-runner faults (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. The locked movement baseline in
`docs/BASELINE-MOVEMENT.md` (walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id)
is unchanged and `python3 scripts/baseline.py verify` passes. Sprint lean, `BACKWARD_DOT`
and the gait fix `8231eeb9` values stay untouched.

## What pass 13 audited

Pass 12 landed as `f0ee5535` (20 TEST ONLY rounds, suite 2789 tests after the map audit
pass 12 repo rebase). Pass 13 starts from its open items and new problems:
(1) proof attributes use signed half-way rounding `math.floor(value * 10 + 0.5) / 10`, so
negative ties such as `-45.05` publish `-45.0` while `+45.05` publishes `45.1`;
(2) on the stop frame `HG_PoseYaw` returns to 0 while `HG_Facing` holds the body facing;
(3) the local no-camera FOV branch keeps the last global sum instead of publishing base 70;
(4) carried records: single `EASE["turn"]` string-key site, direct-caller world-axis
fallback, backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`, back diagonal `0.80 [est], midpoint`,
lateral diagonal slide `0.7888`, exact-pole roll coupling.
Fresh roasting found four more items: dead per-frame `runner.dir`/`blend`/`wanted` table
allocations in `turn`; a one-frame lag if non-zero direction rows ever publish `outBank`,
`outWaist` or `outArmOpen`; dead `runner.stateSpeed` and `runner.leanDeg` eases that are
not published; and `detach` leaves local FOV state to the next character reset.

No gait swing/planted value, no stride row, no sprint lean (`3` walk / `8` sprint), no
`BACKWARD_DOT` (`-0.2`), no `BURST_SPEED` and no `8231eeb9` gait fix value changed. The
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` and the fresh laptop Play pass on
current main are recorded, not changed. No Studio Play ran here.

## Fixes in the pose-runner lane

1. **Proof rounding is symmetric.** Added `MovePose.roundProof(value, scale)` at the end
   of `MovePose.luau` (after the guarded baseline lines): positive values use
   `math.floor(scaled + 0.5) / factor`, negative values use `-math.floor(-scaled + 0.5) /
   factor`. Half-way ties now move away from zero on both signs: `45.05 -> 45.1`,
   `-45.05 -> -45.1` and `-0.05 -> -0.1`; non-tie values keep the same one-decimal or
   two-decimal result as before. All 21 numeric proof attributes in `MovePoseRunner` use
   `MovePose.roundProof`; no `math.floor(` remains in the runner.
2. **No-camera FOV publishes base, not a stale sum.** In `MovePoseRunner.easeFov`, the
   local path with no `CurrentCamera` now resets `MovePoseRunner.fov` to `MovePose.FOV.base`,
   resets `fovKick` to 0 and stores/publishes base 70 in `state.outFov`. When the camera
   returns, the 70 -> 78 / 0.4 s ease and the 0.25 s kick start from base again. The remote
   base-70 branch, the local character-change reset, the 0.05 camera write threshold and
   the `HG_PoseFov` write are unchanged.
3. **Dead heading-row tables removed without moving pinned lines.** `turn` created `name`,
   `wanted`, `blend` and a fresh `runner.dir` table every frame, and nothing in the repo or
   tests read them. Lines 244-246 and 251 now carry PASS 13 comments in place of those
   allocations, so the runner stays **735 lines** and pinned lines 193/194 and 535/536
   stay exact. The heading row still comes from `MoveClip.directionFor(runner.headingSigned)`
   and the stride rows still come from `MovePose.ANGLES[runner.heading]`.
4. **Stale exact formula pins updated.** Pass 6, 7, 8, 9, 10, 11, 12 and R6 round 19 exact
   `SetAttribute` formula strings now name `MovePose.roundProof(...)`; pass 12 round 06
   checks the symmetric fix, and pass 12 round 19 keeps its historical `2789` count record.
   Every prior movement test file keeps its test count (pass 6 to 12 have 20 tests each).

No locked baseline line, guarded token or pinned runner line moved: runner stays 735
lines, pinned lines 193/194 and 535/536 stay exact, and guarded `MovePose` lines remain
`[35, 115, 143, 149, 193, 196]`.

## Closed numbers used in pass 13

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| clip stride per cycle | walk **4.08**, sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| gait rows | reach **2.0**, stance **0.5**, lift **55** | `MovePose.GAIT` |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` |
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 12 |
| sprint lean | **3** walk / **8** sprint, owner conflict 30-35 vs 18-20 vs ~15 | `MovePose.LEAN`, `docs/SPRINT-LEAN-CONFLICT.md` |
| backward gate | `BACKWARD_DOT = -0.2` denies `Shift+S+A` / `Shift+S+D` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-PROOF-R2.md` |
| gait fix | `8231eeb9` values untouched; `BURST_SPEED = SPRINT_SPEED` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-FIX-R3.md` |
| FOV | **70 -> 78** over **0.4 s**, kick **4** / **0.25 s**; local only; remote base **70**; no camera resets to **70** | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| heading ease / yaw ease | heading **0.12 s**, row yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| proof rounding | symmetric half-away-from-zero, 1 decimal / 2 decimals / 3 decimals | `MovePose.roundProof` |
| pitch / roll / waist / arm open | 0 in all 8 rows | `MovePose.ANGLES` |

## Round log

### Round 01 - Tree, rebase, locked baseline, priors and counts
**Roasted:** started from pass 12 `f0ee5535`; fetched `origin/main` and checked the tree.
`git rev-list --count HEAD..FETCH_HEAD` read 0 at session start. Pass 12 report
`docs/MOVEMENT-AUDIT-PASS12.md` was read first; priors `docs/MOVEMENT-AUDIT-PASS1.md` to
`PASS12` exist and passes 2 to 12 keep 20 round headings each. `python3 scripts/baseline.py
verify` prints `BASELINE OK`. Runner is 735 lines; pinned runner lines 193/194 and 535/536
and guarded `MovePose` lines `[35,115,143,149,193,196]` are in place. The starting suite is
2789 tests (297 skipped, 2 known pre-existing failures). Pass 13 is TEST ONLY; no Studio
Play frame was captured here.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; prior reports intact; no Studio work.
**New problems:** none from the tree; pass 12 open items and fresh findings are audited in
rounds 02 to 16.

### Round 02 - Symmetric proof rounding fixes the negative tie bias (fix)
**Roasted:** every proof attribute used `math.floor(value * scale + 0.5) / scale`, so a
negative half-way tie rounded toward zero: `-45.05 * 10 + 0.5 = -450.0` published `-45.0`
while `+45.05` published `45.1`. Fixed by adding `MovePose.roundProof(value, scale)` at the
end of `MovePose.luau`; positive values use `math.floor(scaled + 0.5) / factor`, negative
values use `-math.floor(-scaled + 0.5) / factor`. All 21 numeric proof attributes in
`MovePoseRunner` (`HG_PoseYaw`, `HG_PoseLean`, `HG_PoseBank`, `HG_PoseWaist`,
`HG_PoseArmOpen`, `HG_PoseStride`, `HG_PoseSpeed`, `HG_PoseTrueSpeed`, `HG_PoseSprint`,
`HG_PoseFov`, `HG_ClipSpeed`, `HG_HeadingAngle`, `HG_Facing`, `HG_PoseTuck`,
`HG_TuckElapsed`, `HG_TuckHip`, `HG_TuckTorso`, `HG_PoseTurnBank`, `HG_StepLift`,
`HG_PoseLift`, `HG_PoseSide`) now call `MovePose.roundProof`. Non-tie values keep the same
result; no `math.floor(` remains in the runner. The helper sits after the last guarded
line so guarded lines stay `[35,115,143,149,193,196]`; pass 11 wrapped yaw reads 190 and 315 stay normalized to -170 and -45.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (new `roundProof`) and
`projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (21 proof writes).
**Verified:** TEST ONLY. `test_movement_pass13.py` round 02 models `-45.05 -> -45.1`,
`+45.05 -> 45.1`, `-0.05 -> -0.1` and scale 100; prior pass 6 to 12 tests pass; baseline OK;
runner 735 lines.
**New problems:** none new; rounding bias closed. A future proof formula change should call
the same helper, not copy `math.floor(... + 0.5)`.

### Round 03 - Stale exact formula pins updated across prior tests (pin fix)
**Roasted:** the change from inline `math.floor(... + 0.5)` to `MovePose.roundProof(...)`
made exact source pins stale in pass 6 (stride), pass 7/8/9/10/11 (yaw), pass 11 (FOV),
pass 12 (FOV, facing, model and pass 11 pin) and R6 round 19 (`HG_HeadingAngle`). Updated
those exact pins to the helper call; pass 12 round 06 now checks the symmetric result and
that no old yaw formula remains; pass 12 round 19 keeps its historical `2789` count record.
No test was deleted; pass 6 to 12 each keep 20 tests.
**Fixed:** stale source pins in `scripts/test/test_movement_pass6.py`,
`test_movement_pass7.py`, `test_movement_pass8.py`, `test_movement_pass9.py`,
`test_movement_pass10.py`, `test_movement_pass11.py`, `test_movement_pass12.py` and
`test_r6_audit_round19.py`.
**Verified:** TEST ONLY. 190 focused prior movement tests pass; pass 6 to 12 each have 20
tests; baseline OK; no guarded baseline line changed.
**New problems:** none; prior pin debt closed.

### Round 04 - No-camera FOV publishes base 70 and resets the local globals (fix)
**Roasted:** when `workspace.CurrentCamera` was nil, `MovePoseRunner.easeFov` returned
`MovePoseRunner.fov + (MovePoseRunner.fovKick or 0)` and stored it in `state.outFov`, so
`HG_PoseFov` could publish a stale 78 or kick sum even though no camera was being changed.
Fix: the no-camera branch now resets `MovePoseRunner.fov = MovePose.FOV.base`, resets
`fovKick = 0`, stores `state.outFov = MovePoseRunner.fov` and returns base 70. When a camera
returns, the local 70 -> 78 ease and the 0.25 s kick start from base again. The remote
branch still publishes base 70; the local character-change reset, camera write threshold
0.05 and `HG_PoseFov` write are unchanged.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (`easeFov` no-camera
branch).
**Verified:** TEST ONLY. `test_movement_pass13.py` round 04 models the old stale 78 vs new
70 and checks the source reset; pass 1 round 16, R6 round 2 and pass 12 FOV tests pass;
baseline OK; runner 735 lines.
**New problems:** none new; local no-camera FOV now publishes base 70. Camera loss resets
the prior sprint ease (expected, same as a new local character).

### Round 05 - Local FOV ease, kick, reset, remote base and publish sum (verify)
**Roasted:** re-checked the local FOV path after round 04: sprint still eases 70 -> 78 over
0.4 s, the kick still eases 4 degrees over 0.25 s from `HG_SprintBurst`, a new local
character resets `fov = base` and `fovKick = 0`, the camera writes only when the difference
exceeds 0.05, and `state.outFov` is the published value. The remote first check still
returns and stores `MovePose.FOV.base` without touching the local globals. The no-camera
branch now returns base.
**Fixed:** none beyond round 04; FOV values unchanged.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 05 checks source pins and models
the 0.4 s / 0.25 s eases, plus base 70 at 24 frames; pass 11 and 12 FOV tests pass;
baseline OK.
**New problems:** none.

### Round 06 - Stop-frame `HG_PoseYaw` reset is semantic and kept (record)
**Roasted:** when the stick is released, `MovePoseRunner.turn` sets `headingSigned = 0` and
writes `state.outYaw = 0` and `state.yaw = 0`, so `HG_PoseYaw` returns to 0 and the idle
row eases to forward `stride = 1.00`; `HG_Facing` keeps the held `runner.yaw` body facing.
Changing yaw to hold the last stick angle would keep a strafe or back row stride while
standing and would break the idle forward row contract. Decision: keep the stop-frame
reset to forward as a semantic proof note; round 06 records it and does not change the
source.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 06 checks the stop branch source
and models held facing -90 with heading 0; pass 7 to 12 stop/turn tests pass; baseline OK.
**New problems:** stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing` holds facing;
recorded for proof readers as a semantic split, not a fault.

### Round 07 - Dead `runner.dir` heading blend tables removed (fresh fix)
**Roasted:** `turn` allocated a new `runner.dir` table every frame from `blend`, which
itself allocated from `wanted`, and nothing in the source or test tree read `runner.dir`,
`blend` or `wanted`. The dead path was two per-frame table allocations per character and
also carried `leanDeg` into an unread field. Fix: replace lines 244-246 and 251 with PASS 13
comment lines, preserving 735 lines and all baseline pins. The heading row still comes from
`MoveClip.directionFor(runner.headingSigned)` and direction rows still come from
`MovePose.ANGLES[runner.heading]`.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (dead heading-row
blend and `runner.dir` allocation removed in place).
**Verified:** TEST ONLY. `test_movement_pass13.py` round 07 checks line 735, pinned lines
193/194 and 535/536 and no `runner.dir`/`blend` code; pass 10 to 12 turn tests pass;
baseline OK.
**New problems:** none; no pose output changed. `runner.leanDeg` is now fully dead except
its teleport reset (round 09).

### Round 08 - Row bank, waist and arm open publish one frame late if ever non-zero (fresh record)
**Roasted:** in `tick`, `MovePose.step` copies `state.outBank`, `state.outWaist` and
`state.outArmOpen` from the current row fields before `MovePoseRunner.turn` eases
`state.bank`, `state.waist` and `state.armOpen` from the same-frame heading row. With all
eight rows currently zero (0 in every row), all three published values stay 0 and no
current fault shows. If a later pass writes non-zero bank, waist or arm-open rows, those
three proof attributes would lag one frame behind the row. Logged, not changed: reordering
`step` and `turn` would touch pinned lane lines.
**Fixed:** none; fresh record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 08 checks step-before-turn order,
all-zero row values and the logged note; baseline OK.
**New problems:** one-frame lag for non-zero row bank/waist/armOpen recorded for any future
non-zero row.

### Round 09 - Dead `stateSpeed` and `leanDeg` eases logged (fresh record)
**Roasted:** `tick` eases `runner.stateSpeed` and `runner.leanDeg` every frame after the
removal of `runner.dir`, but neither field is published or read by `MovePoseRunner`;
`state.outLean` comes from `MovePose.step` (`state.leanSpeed` and the beat), and the clip
reads `bodySpeed`. `leanDeg` remains on the teleport reset line pinned by pass 1 round 04.
Logged, not removed: it is harmless stored state and removing it would churn prior pins.
**Fixed:** none; fresh record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 09 checks both eases exist and no
publish line reads them; pass 1 round 04 and pass 11 ease-count tests pass; baseline OK.
**New problems:** dead `runner.stateSpeed` and `runner.leanDeg` per-frame eases recorded
as cleanup debt.

### Round 10 - Single `EASE["turn"]` string key and guarded lines unchanged (carry)
**Roasted:** re-checked the baseline guard regex
`turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection`.
The heading ease still has one `MovePose.EASE["turn"]` site inside
`MovePose.easeHeadingYaw`; the new `MovePose.roundProof` function sits after the last
guarded function and adds no guarded token. Guarded `MovePose` lines stay
`[35,115,143,149,193,196]`; hashes match the baseline note.
**Fixed:** none; carry recorded.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 10 checks one string-key site,
guarded line numbers and `baseline.py verify` OK.
**New problems:** one string-key site remains by the locked baseline guard; carried.

### Round 11 - Direct-caller world-axis fallback still eases once (carry)
**Roasted:** with invalid input headings (`nil`, `"bogus"`, `""`), `MovePose.step` still
runs the world-axis `directionOf`/`turnToward` fallback and eases `state.yaw` once. With a
valid `input.heading` and no `deferYaw`, it eases once via `easeHeadingYaw`; with
`deferYaw = true` it skips that ease and leaves the row to the runner. Pass 9 to 12 tests
still pin the guarded direct-caller phrase.
**Fixed:** none; fallback by design.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 11 models invalid headings and
direct valid headings; pass 9 to 12 tests pass; baseline OK.
**New problems:** direct callers with a camera still need `input.heading`; carried design
note.

### Round 12 - Backpedal `HG_PoseYaw ±180` vs `HG_Facing 0` stays semantic (carry)
**Roasted:** re-checked back `S` under level 0/90, vertical and nil cameras: heading row
`back`, `backward` true, `turn_body` false, target camera facing, `HG_Facing` 0 under level
0, `HG_PoseYaw` ±180. Stride stays 0.75 -> 3.06 walk / 3.765 sprint; walkReverse still
negates `WalkAnim`/`RunAnim` speed; the locked baseline passes.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 12 checks row 0.75, stride values,
walkReverse and the back-reversal note; baseline OK.
**New problems:** semantic split remains a reader note; no change.

### Round 13 - Back diagonal `0.80 [est], midpoint` unchanged (carry)
**Roasted:** `backLeft` and `backRight` stay 0.80 `[est], midpoint`; stride 3.264 walk /
4.016 sprint; contact separation 1.632 / 2.008. `plans/CLIP-SPEC-v2.md` still tags both
rows `[est], midpoint`; the first Play back diagonal read `3.41` vs `1.632` is in the gait
overlap lane, not changed here.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 13 checks rows, stride/separation
and the CLIP-SPEC tag; baseline OK.
**New problems:** back diagonal 0.80 still needs one real Play stride read on current main.

### Round 14 - Lateral slide 0.7888 and hip writer untouched (carry)
**Roasted:** lateral diagonal slide stays 0.7888 of diagonal speed; rigid R6 has only X hip
joints and the X-only hip writer cannot remove lateral slip without a second sideways
joint writer. Pass 13 changes no `MoveStride.luau`, no hip writer and no gait table; the
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` lane is untouched. `MovePose` has
no `MoveStride` or `Camera` code.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 14 checks the 0.7888 record and
source boundaries; baseline OK.
**New problems:** lateral slide 0.7888 remains an owner/gait-lane record.

### Round 15 - Exact-pole camera roll coupling stays inherent (carry)
**Roasted:** at the exact pole (vertical camera), `flatYaw` reads the screen-up axis and a
45 degree camera roll rotates the flat heading by 45 degrees; yaw and roll are one degree
of freedom there. `roundProof` does not touch `flatYaw`; the helper still sits after the
last guarded line and its forward declaration stays at line 36.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 15 checks roll changes the flat
yaw at the pole and the helper is present; baseline OK.
**New problems:** exact-pole roll stays inherent yaw/roll coupling; carried.

### Round 16 - Camera rows, proof attributes and publish order (verify)
**Roasted:** re-checked all 8 stick directions under 11 camera poses: rows converge to
`0, 45, 90, 135, 180, -135, -90, -45`; `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` are
written after `turn` and `walkReverse`; `publish` writes `HG_PoseDirection`, `HG_PoseYaw`,
`HG_PoseLean`, `HG_PoseBank`, `HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseStride`,
`HG_PoseSpeed`, `HG_PoseTrueSpeed`, `HG_PoseSprint`, `HG_PoseFov`; `publishFeel` writes
`HG_PoseTurnBank`, `HG_StepLift`, `HG_PoseLift`, `HG_PoseSide`. All 21 numeric proof writes
go through `MovePose.roundProof`; no `math.floor(` remains in the runner. `HG_PoseFov`
reads `state.outFov` (local sum, remote base 70, or no-camera base 70).
**Fixed:** none beyond rounds 02/04/07; order and rounding verified.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 16 models 11 poses x 8 sticks and
checks every attribute write, `roundProof` count and publish order; baseline OK.
**New problems:** fresh Play on current main after pass 13 is owed for the proof
attributes; laptop Play on current main is running outside this chat.

### Round 17 - Gait fix `8231eeb9`, owner calls and Play record untouched
**Roasted:** re-checked the off-limits values: `MovePose.STRIDE` 4.08/5.02, `GAIT`
reach 2.0 / stance 0.5 / lift 55, `ANGLES` rows unchanged; `MoveStride.luau` untouched;
`PlayerMoves` `BURST_SPEED = SPRINT_SPEED`, `BURST_HOLD = 0.20`, `BACKWARD_DOT = -0.2`;
`MovePose.LEAN` walk 3 / sprint 8. The remote gait fix `8231eeb9` values are not changed;
chat `c33e6298-43e0-4b66-aace-c74a198c9213` overlap is recorded. A fresh laptop Play pass
is running on current main; no frame was captured from this cloud chat.
**Fixed:** none in gait or owner calls; record only.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 17 checks the gait/lean/burst/
backward values and report record; baseline OK.
**New problems:** sprint lean 30-35 vs 18-20 vs ~15 and `Shift+S+A`/`Shift+S+D` denied by
`BACKWARD_DOT = -0.2` stay owner calls; fresh Play owed.

### Round 18 - Docs, report, feed, queue, board heading and move doc
**Roasted:** appended the pass 13 section to `docs/MOVE-POSE.md` (symmetric `roundProof`,
no-camera FOV reset, dead `runner.dir` removal, stop-frame semantic and fresh records);
added this `docs/MOVEMENT-AUDIT-PASS13.md` (20 TEST ONLY rounds) and
`scripts/test/test_movement_pass13.py` (20 tests); added pass 13 feature and not-proven
entries in `projects/hidden-gems/progress.json`, a DONE row in `plans/QUEUE-REPO.md`, and
posted the `BOARD-BUFFY.md` heading through
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 13: ..."`
(topic starts with `claim holds;`, claim in `plans/BOOFY-CLAIM.md`). No off-limits file
touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files and parked
chibis/mine files are untouched.
**Fixed:** docs, report, feed, queue, board heading, move doc; count mirror through
`maintain.py` in round 19.
**Verified:** TEST ONLY. `test_movement_pass13.py` round 18 checks docs/feed/queue/board
entries and `baseline.py verify` OK.
**New problems:** none beyond recorded items.

### Round 19 - Count mirror and full suite on the rebased tree
**Roasted:** ran the full default workspace suite (no `.tools`) after the pass 13 edits on
the rebased tree: **2809 tests, 297 skipped, 2 failures** — the 2 known pre-existing
(`test_every_push_posts`, `test_standing_rules`) outside the movement lane; no pass 13
test fails. Refreshed README/feed mirror with `python3 scripts/maintain.py --write
--ack-source --tests 2809`; `maintain.py --check --tests 2809` passes. 20 pass 13 tests,
20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests and 20 pass 8 tests
pass; baseline OK.
**Fixed:** count mirror and feed source acknowledgement via `maintain.py`.
**Verified:** TEST ONLY. Full suite counts recorded; `maintain.py --check --tests 2809`
passes; `baseline.py verify` OK; no Studio Play claim.
**New problems:** the 2 known pre-existing failures stay outside this lane; pass 13 adds
no failures.

### Round 20 - Close-out, open debt and next items
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no
Studio work, no save, no publish, no new Studio Play frame was captured here. Pass 13 fixed
real lane problems: symmetric `roundProof` for all 21 proof attributes (round 02), stale
prior formula pins (round 03), no-camera FOV base-70 reset and publish (round 04), and dead
`runner.dir`/blend table allocations removed with 735 lines kept (round 07). Re-checked and
recorded: stop-frame `HG_PoseYaw` semantic split (round 06), row bank/waist/armOpen
one-frame lag if non-zero rows arrive (round 08), dead `stateSpeed`/`leanDeg` eases (round
09), single `EASE["turn"]` string key, direct-caller world-axis fallback, backpedal
`HG_PoseYaw ±180` vs `HG_Facing 0`, back diagonal `0.80 [est], midpoint`, lateral diagonal
slide `0.7888`, exact-pole roll, gait fix `8231eeb9` untouched. Owner calls stay unchanged:
sprint lean 30-35 vs 18-20 vs ~15; `BACKWARD_DOT = -0.2` denies `Shift+S+A`/`Shift+S+D`
while shot 07 expects sprint. Locked baseline walk 18, sprint 26, turn, walkReverse,
rigidity and walk clip id unchanged (`BASELINE OK`); runner 735 lines with pinned lines
193/194 and 535/536 kept. Full suite on the rebased tree in the default workspace (no
`.tools`): **2809 tests, 297 skipped, 2 failures** (2 known pre-existing); no pass 13
failure. All 20 pass 13 tests, 20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass
9 tests and 20 pass 8 tests pass; count mirror 2809.
**Fixed:** rounds 02 symmetric `roundProof`, round 03 stale pins, round 04 no-camera FOV,
round 07 dead `runner.dir` removal, round 18 docs/feed/queue/board, round 19 count mirror.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass13.py` 20 pass; pass 12, pass 11,
pass 10, pass 9 and pass 8 20 pass each; `maintain.py --check --tests 2809` passes; prior
pass 1 to 12 reports intact; `post_heading.py` added one heading with 0 older headings
lost; no Studio Play claim.
**New problems:** (1) fresh Play on current main after pass 13 is owed for proof
attributes, rotated camera, back, back diagonal and gait rows; laptop Play on current main
is running outside this chat; (2) stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing`
holds facing (semantic, recorded); (3) row bank/waist/armOpen one-frame lag if non-zero
rows arrive; (4) dead `stateSpeed`/`leanDeg` eases; (5) `detach` leaves local FOV state to
the next character reset; (6) single `EASE["turn"]` string-key site remains by guarded
baseline; (7) direct callers with a camera still need `input.heading`; (8) backpedal
`HG_PoseYaw ±180` vs `HG_Facing 0` semantic split; (9) back diagonal `0.80 [est], midpoint`
needs one Play stride read; (10) lateral diagonal slide `0.7888` cannot be locked by the
X-only hip writer; (11) exact pole camera roll stays inherent yaw/roll coupling; (12)
sprint lean 30-35 vs 18-20 vs ~15 stays owner call; (13) `Shift+S+A`/`Shift+S+D` denied by
`BACKWARD_DOT = -0.2` vs runbook shot 07 stays owner call; (14) gait overlap chat
`c33e6298-43e0-4b66-aace-c74a198c9213` and gait fix `8231eeb9` values untouched; (15) cold
`.tools` Luau/lint was not installed in this pass, so CPU and lint remain pass 11
cloud-host/earlier records; (16) 2 known pre-existing failures stay outside this lane;
(17) carried open records: planted 0.70, separation 2.04/2.51, sole 1.03 ±0.15, sprint 26
for 8 s, stride pop 0.255/0.314, back diagonal 0.80, lateral 0.7888. Closed in pass 13:
negative half-way rounding bias, local no-camera FOV stale sum, dead `runner.dir` tables.
