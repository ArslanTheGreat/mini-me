# Movement audit pass 14 - 20 rounds on the pass 13 open items and fresh pose-runner faults (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. The locked movement baseline in
`docs/BASELINE-MOVEMENT.md` (walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id)
is unchanged and `python3 scripts/baseline.py verify` passes. Sprint lean, `BACKWARD_DOT`
and the gait fix `8231eeb9` values stay untouched.

## What pass 14 audited

Pass 13 landed as `cdf3dc51` (20 TEST ONLY rounds, suite 2809 tests). Pass 14 starts from
its open items and new problems:
(1) row `bank`/`waist`/`armOpen` would publish one frame late if non-zero rows arrive;
(2) `runner.stateSpeed` and `runner.leanDeg` were eased every frame but not published;
(3) `detach` left local FOV state and camera FOV to the next character reset;
(4) stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing` holds facing (semantic, kept
unless a real fault is found);
(5) carried records: single `EASE["turn"]` string-key site, direct-caller world-axis
fallback, backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`, back diagonal `0.80 [est], midpoint`,
lateral diagonal slide `0.7888`, exact-pole roll coupling.
Fresh roasting found four more records: exact 180 facing normalizes to `-180` while the back
row yaw publishes `+180`; `HG_ClipSpeed`, `HG_PoseSpeed` and `HG_PoseTrueSpeed` are three
different numbers; the legacy clip-track subsystem (`playClips`/`trackFor`/`kill`/`purge`/
`TRACKS`) is still defined though `tick` no longer calls `playClips`; and `walkReverse`
scans every playing animation track each frame.

No gait swing/planted value, no stride row, no sprint lean (`3` walk / `8` sprint), no
`BACKWARD_DOT` (`-0.2`), no `BURST_SPEED` and no `8231eeb9` gait fix value changed. The
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` and the fresh laptop Play pass on
current main are recorded, not changed. No Studio Play ran here.

## Fixes in the pose-runner lane

1. **Row bank, waist and arm open publish on the same frame.** `MovePoseRunner.turn` now
   recomputes `state.outBank`, `state.outWaist` and `state.outArmOpen` from the eased
   `state.bank`, `state.waist` and `state.armOpen` after its row eases, using the same
   `moving01 = math.clamp((state.speed or 0) / WALK_SPEED, 0, 1)` factor and `moving` flag
   as `MovePose.step`. The code is appended to the existing line 253 with no new lines, 735
   lines stay, and pinned lines 193/194 and 535/536 stay exact. All eight current rows remain
   zero, so current recordings do not change; a future non-zero row now publishes same-frame
   instead of one frame late.
2. **Dead `stateSpeed` and `leanDeg` eases removed.** Lines 500, 503 and 504 are now PASS 14
   comments in place of the dead `runner.stateSpeed` ease, `leanTarget` local and
   `runner.leanDeg` ease. `bodySpeed` still feeds `HG_ClipSpeed` and the clip state;
   `MovePose.step` still computes `state.leanSpeed` and `outLean`. The pinned teleport reset
   line that zeroes `runner.stateSpeed`/`runner.leanDeg` stays untouched, and the runner
   stays **735 lines**.
3. **Detach clears local FOV state and restores the camera base.** In
   `MovePoseRunner.detach`, when `MovePoseRunner.fovCharacter == character`, it resets
   `fov = MovePose.FOV.base`, `fovKick = 0`, `fovCharacter = nil`, and writes base 70 to
   `workspace.CurrentCamera` when the difference exceeds 0.05. A remote character detach
   leaves the local FOV state and camera alone. `MovePoseRunner.clearTracks(character);
   return true` is kept on the same line, and the runner stays 735 lines.
4. **Stale pins updated.** Pass 13 round 09 now checks the dead eases are gone; the pass 4
   and `test_move_pose_runner` `leanTarget` pins now check the live shared `MovePose.step`
   line instead of the removed runner copy. Pass 1 round 04's teleport reset pin is kept;
   every prior movement test file keeps its test count (pass 6 to 13 have 20 tests each).

No locked baseline line, guarded token or pinned runner line moved: runner stays 735
lines, pinned lines 193/194 and 535/536 stay exact, and guarded `MovePose` lines remain
`[35, 115, 143, 149, 193, 196]`.

## Closed numbers used in pass 14

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| clip stride per cycle | walk **4.08**, sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| gait rows | reach **2.0**, stance **0.5**, lift **55** | `MovePose.GAIT` |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` |
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 13 |
| sprint lean | **3** walk / **8** sprint, owner conflict 30-35 vs 18-20 vs ~15 | `MovePose.LEAN`, `docs/SPRINT-LEAN-CONFLICT.md` |
| backward gate | `BACKWARD_DOT = -0.2` denies `Shift+S+A` / `Shift+S+D` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-PROOF-R2.md` |
| gait fix | `8231eeb9` values untouched; `BURST_SPEED = SPRINT_SPEED` | `PlayerMoves.luau`, `docs/MOVEMENT-PLAY-FIX-R3.md` |
| FOV | **70 -> 78** over **0.4 s**, kick **4** / **0.25 s**; local only; remote base **70**; no camera resets to **70**; detach restores base **70** | `MovePose.FOV`, `MovePoseRunner.easeFov`, `MovePoseRunner.detach` |
| heading ease / yaw ease | heading **0.12 s**, row yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| proof rounding | symmetric half-away-from-zero, 1 decimal / 2 decimals / 3 decimals | `MovePose.roundProof` |
| pitch / roll / waist / arm open | 0 in all 8 rows | `MovePose.ANGLES` |

## Round log

### Round 01 - Tree, rebase, locked baseline, priors and counts
**Roasted:** started from pass 13 `cdf3dc51`; fetched `origin/main` after reading `AGENTS.md`
and the Roblox playbook; `git rev-list --count HEAD..FETCH_HEAD` read 0 at session start.
Pass 13 report `docs/MOVEMENT-AUDIT-PASS13.md` was read first; priors
`docs/MOVEMENT-AUDIT-PASS1.md` to `PASS13` exist and passes 2 to 13 keep 20 round headings
each. `python3 scripts/baseline.py verify` prints `BASELINE OK`. Runner is 735 lines; pinned
runner lines 193/194 and 535/536 and guarded `MovePose` lines `[35,115,143,149,193,196]` are
in place. The starting suite is 2809 tests (297 skipped, 2 known pre-existing failures).
Pass 14 is TEST ONLY; no Studio Play frame was captured here.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; prior reports intact; no Studio work.
**New problems:** none from the tree; pass 13 open items and fresh findings are audited in
rounds 02 to 15.

### Round 02 - Row bank, waist and arm open publish on the same frame (fix)
**Roasted:** `MovePose.step` copied `state.outBank`, `state.outWaist` and `state.outArmOpen`
from `state.bank`/`waist`/`armOpen` before `MovePoseRunner.turn` eased the row values, so a
future non-zero row would publish one frame late. Fix: after the four zero-row eases on
existing line 253, `turn` computes `moving01 = math.clamp((runner.state.speed or 0) /
MovePose.WALK_SPEED, 0, 1)` and rewrites `outBank`, `outWaist`, `outArmOpen` from the eased
row values with the same `moving` gate as `MovePose.step`. With the current all-zero rows
the values stay 0; with a modelled non-zero row target (6 degrees, 1/60 s enter ease) the
step value would read 0 while the turn recompute publishes the same ~0.72 degree bank on
the same frame. Runner stays 735 lines; no new line moved a pinned number.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (line 253 appends
same-frame `outBank`/`outWaist`/`outArmOpen` recompute).
**Verified:** TEST ONLY. `test_movement_pass14.py` round 02 models the old lag and the
same-frame value; pass 12/13 row and pause tests pass; baseline OK; runner 735 lines.
**New problems:** none new; one-frame row lag closed.

### Round 03 - Dead `stateSpeed` and `leanDeg` eases removed (fix)
**Roasted:** `runner.stateSpeed` and `runner.leanDeg` were eased every frame but neither was
published or read; `bodySpeed` feeds `HG_ClipSpeed` and the clip state, while
`MovePose.step` computes `state.leanSpeed` and `state.outLean`. Fix: lines 500, 503 and 504
are PASS 14 comments, removing the dead stateSpeed ease, local leanTarget and leanDeg ease;
the pinned teleport reset line that zeroes both fields stays, and the runner stays 735 lines.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (lines 500/503/504
replaced in place; no active `runner.stateSpeed`/`runner.leanDeg` ease remains).
**Verified:** TEST ONLY. `test_movement_pass14.py` round 03 checks the comments, absent
eases, kept teleport line and 735 lines; pass 12/13 tests pass; baseline OK.
**New problems:** none new; dead eased fields closed. `HG_ClipSpeed`/`HG_PoseSpeed`/
`HG_PoseTrueSpeed` remain three different proof numbers (round 14).

### Round 04 - Stale pins updated for removed dead eases (pin fix)
**Roasted:** removing the dead runner lean copy made three old pins stale: pass 13 round 09
checked the dead ease lines existed; pass 4 and `test_move_pose_runner` pinned the dead
runner `local leanTarget` line. Updated pass 13 round 09 to check the dead eases are gone
and the PASS 14 comments are present; updated both `leanTarget` pins to check the live
shared `MovePose.step` line `local leanTarget = if state.trueSpeed > 0.6 then
MovePose.leanFor(state.trueSpeed) else 0`. Pass 1 round 04's teleport reset pin is kept.
Every prior movement test file keeps its test count (pass 6 to 13 each 20 tests).
**Fixed:** stale pins in `scripts/test/test_movement_pass13.py`,
`scripts/test/test_movement_pass4.py` and `scripts/test/test_move_pose_runner.py`.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 04 checks updated pins and counts;
227 focused movement tests pass; baseline OK; no guarded line changed.
**New problems:** none; stale pin debt closed.

### Round 05 - Detach clears local FOV state and restores camera base (fix)
**Roasted:** `detach` destroyed the align/attach and cleared tracks, but left
`MovePoseRunner.fov`, `fovKick` and `fovCharacter` on the detached local character until
the next character reset; a dead local character could also leave the camera at the last
FOV. Fix: in `detach`, when `fovCharacter == character`, reset `fov = MovePose.FOV.base`,
`fovKick = 0`, `fovCharacter = nil`, and write base 70 to `CurrentCamera` when the
difference exceeds 0.05. A remote character detach leaves the local globals and camera
alone. `MovePoseRunner.clearTracks(character); return true` is kept on the same line; runner
735 lines.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (`detach` local FOV
reset and camera base restore).
**Verified:** TEST ONLY. `test_movement_pass14.py` round 05 models local detach
(77.2 + 2.1 kick, camera 79.3 -> base 70, kick 0, fovCharacter nil) and remote detach
(no change); pass 1 round 05, R6 round 2 and pass 12/13 tests pass; baseline OK.
**New problems:** none new; detach stale FOV state closed.

### Round 06 - Local FOV ease, kick, no-camera and remote base regression (verify)
**Roasted:** re-checked FOV after round 05: local sprint still eases 70 -> 78 over 0.4 s,
the 4 degree kick over 0.25 s from `HG_SprintBurst`, new local character resets base and
kick, the camera writes above 0.05, remote returns/stores base 70, and the no-camera branch
resets base 70. Detach now resets local state and camera at base 70. FOV values unchanged.
**Fixed:** none beyond round 05.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 06 checks source pins and models
the 0.4 s / 0.25 s eases; pass 11, 12 and 13 FOV tests pass; baseline OK.
**New problems:** none.

### Round 07 - Stop-frame `HG_PoseYaw` reset stays semantic (record)
**Roasted:** re-checked stop-frame behavior: releasing the stick sets `headingSigned = 0`,
writes `outYaw = 0` and `state.yaw = 0`, eases the row to forward stride 1.00 while
`HG_Facing` keeps the held `runner.yaw`. No real fault found: holding the last stick yaw
would hold a strafe/back stride row while standing. Decision: keep stop-frame
`HG_PoseYaw` returning to 0 as a semantic proof note; no source change.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 07 checks source and models held
facing -90 with heading 0; pass 7 to 13 stop/turn tests pass; baseline OK.
**New problems:** stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing` holds facing remains
a semantic reader note; not a fault.

### Round 08 - Single `EASE["turn"]` string key and guarded lines unchanged (carry)
**Roasted:** re-checked the baseline guard regex
`turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection`.
The heading ease still has one `MovePose.EASE["turn"]` site inside
`MovePose.easeHeadingYaw`; `MovePose.roundProof` sits after the last guarded function and
adds no guarded token. Guarded `MovePose` lines stay `[35,115,143,149,193,196]`; pass 11
wrapped yaw reads 190 and 315 stay normalized to -170 and -45.
**Fixed:** none; carry recorded.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 08 checks one string-key site,
guarded line numbers and `baseline.py verify` OK.
**New problems:** one string-key site remains by the locked baseline guard; carried.

### Round 09 - Direct-caller world-axis fallback still eases once (carry)
**Roasted:** with invalid headings (`nil`, `"bogus"`, `""`), `MovePose.step` still runs the
world-axis `directionOf`/`turnToward` fallback and eases `state.yaw` once. With a valid
`input.heading` and no `deferYaw`, it eases once via `easeHeadingYaw`; with
`deferYaw = true` it skips that ease and leaves the row to the runner.
**Fixed:** none; fallback by design.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 09 models invalid and direct valid
headings; pass 9 to 13 tests pass; baseline OK.
**New problems:** direct callers with a camera still need `input.heading`; carried design
note.

### Round 10 - Backpedal `HG_PoseYaw ±180` vs `HG_Facing 0` stays semantic (carry)
**Roasted:** re-checked back `S`: heading row `back`, `backward` true, `turn_body` false,
camera facing kept, `HG_Facing` 0 under level 0, `HG_PoseYaw` ±180. Stride stays 0.75 ->
3.06 walk / 3.765 sprint; walkReverse still negates `WalkAnim`/`RunAnim` speed; locked
baseline passes.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 10 checks row 0.75, stride values,
walkReverse and the back-reversal note; baseline OK.
**New problems:** semantic split remains a reader note; no change.

### Round 11 - Back diagonal `0.80 [est], midpoint` unchanged (carry)
**Roasted:** `backLeft` and `backRight` stay 0.80 `[est], midpoint`; stride 3.264 walk /
4.016 sprint; contact separation 1.632 / 2.008. `plans/CLIP-SPEC-v2.md` still tags both
rows `[est], midpoint`; the first Play back diagonal read `3.41` vs `1.632` is in the gait
overlap lane, not changed here.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 11 checks rows, stride/separation
and the CLIP-SPEC tag; baseline OK.
**New problems:** back diagonal 0.80 still needs one real Play stride read on current main.

### Round 12 - Lateral slide 0.7888 and hip writer untouched (carry)
**Roasted:** lateral diagonal slide stays 0.7888 of diagonal speed; rigid R6 has only X hip
joints and the X-only hip writer cannot remove lateral slip without a second sideways
joint writer. Pass 14 changes no `MoveStride.luau`, no hip writer and no gait table; the
gait overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213` lane is untouched. `MovePose` has
no `MoveStride` or `Camera` code.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 12 checks the 0.7888 record and
source boundaries; baseline OK.
**New problems:** lateral slide 0.7888 remains an owner/gait-lane record.

### Round 13 - Exact-pole camera roll coupling stays inherent (carry)
**Roasted:** at the exact pole (vertical camera), `flatYaw` reads the screen-up axis and a
45 degree camera roll rotates the flat heading by 45 degrees; yaw and roll are one degree
of freedom there. `roundProof` and the pass 14 fixes do not touch `flatYaw`; the helper
stays after the last guarded line and its forward declaration stays at line 36.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 13 checks roll changes the flat
yaw at the pole and the helper is present; baseline OK.
**New problems:** exact-pole roll stays inherent yaw/roll coupling; carried.

### Round 14 - Fresh record: 180 facing sign and three speed proof numbers (record)
**Roasted:** `runner.yaw = (current + step + 180) % 360 - 180` maps an exact 180 degree
facing to `-180`, so `HG_Facing` can read `-180` while the back row `HG_PoseYaw` publishes
`+180`; both stay in the -180 to 180 range and point the same way, so this is a sign
semantic note, not a fault. Also `HG_ClipSpeed` publishes raw `bodySpeed`, `HG_PoseSpeed`
publishes eased `state.speed`, and `HG_PoseTrueSpeed` publishes raw `trueSpeed`: three
different numbers during acceleration and stops. Logged as proof reader notes; no change.
**Fixed:** none; fresh records only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 14 models the 180 -> -180
normalization and checks the three publish expressions; baseline OK.
**New problems:** `HG_Facing` reads -180 at an exact half turn while back row yaw is +180;
`HG_ClipSpeed`/`HG_PoseSpeed`/`HG_PoseTrueSpeed` can differ during speed changes; recorded.

### Round 15 - Fresh record: dead clip-track subsystem and walkReverse scan (record)
**Roasted:** `playClips`, `trackFor`, `kill`, `purge` and `TRACKS` remain defined in the
runner, but `tick` never calls `playClips`; the stock R6 `Animate` clips own the tracks and
`clearTracks` on detach only clears the empty table. Pass 1 round 01/05 tests still pin
those helpers, so removing the dead subsystem would touch prior pins and the 735-line
layout; logged as cleanup debt, not changed. Also `walkReverse` calls
`animator:GetPlayingAnimationTracks()` every frame and adjusts WalkAnim/RunAnim speed when
the sign is wrong; kept because the stock Animate script can rewrite speed, logged as a
perf note with no measurement.
**Fixed:** none; fresh records only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 15 checks the helpers exist, `tick`
does not call `playClips`, and walkReverse contains the track scan; baseline OK.
**New problems:** legacy clip-track helpers (`playClips`/`trackFor`/`kill`/`purge`/`TRACKS`)
remain dead code by drift; `walkReverse` scans every playing track each frame; recorded.

### Round 16 - Camera rows, proof attributes and publish order (verify)
**Roasted:** re-checked all 8 stick directions under 11 camera poses: rows converge to
`0, 45, 90, 135, 180, -135, -90, -45`; `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` are
written after `turn` and `walkReverse`; `publish` writes `HG_PoseDirection`, `HG_PoseYaw`,
`HG_PoseLean`, `HG_PoseBank`, `HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseStride`,
`HG_PoseSpeed`, `HG_PoseTrueSpeed`, `HG_PoseSprint`, `HG_PoseFov`; `publishFeel` writes
`HG_PoseTurnBank`, `HG_StepLift`, `HG_PoseLift`, `HG_PoseSide`. All 21 numeric proof writes
go through `MovePose.roundProof`; no `math.floor(` remains in the runner. `HG_PoseFov`
reads `state.outFov` (local sum, remote base 70, no-camera base 70).
**Fixed:** none beyond rounds 02/03/05; order and proof writes verified.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 16 models 11 poses x 8 sticks and
checks every proof write, `roundProof` count and publish order; baseline OK.
**New problems:** fresh Play on current main after pass 14 is owed for proof attributes;
laptop Play on current main is running outside this chat.

### Round 17 - Gait fix `8231eeb9`, owner calls and Play record untouched
**Roasted:** re-checked the off-limits values: `MovePose.STRIDE` 4.08/5.02, `GAIT`
reach 2.0 / stance 0.5 / lift 55, `ANGLES` rows unchanged; `MoveStride.luau` untouched;
`PlayerMoves` `BURST_SPEED = SPRINT_SPEED`, `BURST_HOLD = 0.20`, `BACKWARD_DOT = -0.2`;
`MovePose.LEAN` walk 3 / sprint 8. The remote gait fix `8231eeb9` values are not changed;
chat `c33e6298-43e0-4b66-aace-c74a198c9213` overlap is recorded. A fresh laptop Play pass
is running on current main; no frame was captured from this cloud chat.
**Fixed:** none in gait or owner calls; record only.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 17 checks the gait/lean/burst/
backward values and report record; baseline OK.
**New problems:** sprint lean 30-35 vs 18-20 vs ~15 and `Shift+S+A`/`Shift+S+D` denied by
`BACKWARD_DOT = -0.2` stay owner calls; fresh Play owed.

### Round 18 - Docs, report, feed, queue, board heading and move doc
**Roasted:** appended the pass 14 section to `docs/MOVE-POSE.md` (same-frame row publish,
dead ease removal, detach FOV reset, fresh records); added this
`docs/MOVEMENT-AUDIT-PASS14.md` (20 TEST ONLY rounds) and
`scripts/test/test_movement_pass14.py` (20 tests); added pass 14 feature and not-proven
entries in `projects/hidden-gems/progress.json`, a DONE row in `plans/QUEUE-REPO.md`, and
posted the `BOARD-BUFFY.md` heading through
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 14: ..."`
(topic starts with `claim holds;`, claim in `plans/BOOFY-CLAIM.md`). No off-limits file
touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files and parked
chibis/mine files are untouched.
**Fixed:** docs, report, feed, queue, board heading, move doc; count mirror through
`maintain.py` in round 19.
**Verified:** TEST ONLY. `test_movement_pass14.py` round 18 checks docs/feed/queue/board
entries and `baseline.py verify` OK.
**New problems:** none beyond recorded items.

### Round 19 - Count mirror and full suite on the rebased tree
**Roasted:** ran the full default workspace suite (no `.tools`) after the pass 14 edits on
the rebased tree: **2936 tests, 309 skipped, 8 failures** — the 2 known pre-existing
(`test_every_push_posts`, `test_standing_rules`) outside the movement lane (plus 6 remote out-of-lane failures: `test_map_pass3_round20` respawn banner, `test_pickaxe_pass337` rounds 09/16/19, `test_round17_audit` core pop flash, `test_hl_lm_parity` named map files differ); no pass 14 test fails and no count-mirror test fails. Refreshed README/feed mirror with `python3 scripts/maintain.py --write
--ack-source --tests 2936`; `maintain.py --check --tests 2936` passes. 20 pass 14 tests,
20 pass 13 tests, 20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests
and 20 pass 8 tests pass; baseline OK.
**Fixed:** count mirror and feed source acknowledgement via `maintain.py`.
**Verified:** TEST ONLY. Full suite counts recorded; `maintain.py --check --tests 2936`
passes; `baseline.py verify` OK; no Studio Play claim.
**New problems:** the 2 known pre-existing failures and 6 remote out-of-lane failures stay
outside this lane; pass 14 adds no failures.

### Round 20 - Close-out, open debt and next items
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no
Studio work, no save, no publish, no new Studio Play frame was captured here. Pass 14 fixed
real lane problems: same-frame row bank/waist/armOpen publish with `moving01` (round 02),
dead `stateSpeed`/`leanDeg` eases removed with PASS 14 comment lines (round 03), stale
pins updated for pass 13/4 and `test_move_pose_runner` (round 04), and local FOV state and
camera base reset on `detach` (round 05). Re-checked and recorded: stop-frame `HG_PoseYaw`
semantic split (round 07, kept), exact 180 facing -180 vs back row +180 and the three
speed proof numbers (round 14), dead clip-track helpers `playClips`/`trackFor` and
`walkReverse` per-frame track scan (round 15), single `EASE["turn"]` string key,
direct-caller world-axis fallback, backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`, back
diagonal `0.80 [est], midpoint`, lateral diagonal slide `0.7888`, exact-pole roll, gait fix
`8231eeb9` untouched. Owner calls stay unchanged: sprint lean 30-35 vs 18-20 vs ~15;
`BACKWARD_DOT = -0.2` denies `Shift+S+A`/`Shift+S+D` while shot 07 expects sprint. Locked
baseline walk 18, sprint 26, turn, walkReverse, rigidity and walk clip id unchanged
(`BASELINE OK`); runner 735 lines with pinned lines 193/194 and 535/536 kept. Full suite on
the rebased tree in the default workspace (no `.tools`): **2936 tests, 309 skipped, 8
failures** (2 known pre-existing plus 6 outside the movement lane); no pass 14 failure. All 20 pass 14 tests, 20 pass 13
tests, 20 pass 12 tests, 20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests and 20 pass 8
tests pass; count mirror 2936.
**Fixed:** rounds 02 same-frame row recompute, round 03 dead eases, round 04 stale pins,
round 05 detach FOV reset, round 18 docs/feed/queue/board, round 19 count mirror.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass14.py` 20 pass; pass 13, pass 12,
pass 11, pass 10, pass 9 and pass 8 20 pass each; `maintain.py --check --tests 2936`
passes; prior pass 1 to 13 reports intact; `post_heading.py` added one heading with 0 older
headings lost; no Studio Play claim.
**New problems:** (1) fresh Play on current main after pass 14 is owed for proof
attributes, rotated camera, back, back diagonal and gait rows; laptop Play on current main
is running outside this chat; (2) stop-frame `HG_PoseYaw` returns to 0 while `HG_Facing`
holds facing (semantic, recorded); (3) `HG_Facing` reads -180 at an exact 180 turn while
back row yaw publishes +180 (semantic); (4) `HG_ClipSpeed`, `HG_PoseSpeed` and
`HG_PoseTrueSpeed` can differ during speed changes (proof reader note); (5) legacy
clip-track helpers `playClips`/`trackFor`/`kill`/`purge`/`TRACKS` remain dead code;
(6) `walkReverse` scans every playing track each frame (perf note, no measurement);
(7) single `EASE["turn"]` string-key site remains by guarded baseline; (8) direct callers
with a camera still need `input.heading`; (9) backpedal `HG_PoseYaw ±180` vs `HG_Facing 0`
semantic split; (10) back diagonal `0.80 [est], midpoint` needs one Play stride read;
(11) lateral diagonal slide `0.7888` cannot be locked by the X-only hip writer; (12) exact
pole camera roll stays inherent yaw/roll coupling; (13) sprint lean 30-35 vs 18-20 vs ~15
stays owner call; (14) `Shift+S+A`/`Shift+S+D` denied by `BACKWARD_DOT = -0.2` vs runbook
shot 07 stays owner call; (15) gait overlap chat
`c33e6298-43e0-4b66-aace-c74a198c9213` and gait fix `8231eeb9` values untouched; (16) cold
`.tools` Luau/lint was not installed in this pass, so CPU and lint remain pass 11
cloud-host/earlier records; (17) 2 known pre-existing failures plus 6 remote out-of-lane failures (map pass3 round20, pickaxe pass337 rounds 09/16/19, round17 audit, hl/lm parity) stay outside this lane;
(18) carried open records: planted 0.70, separation 2.04/2.51, sole 1.03 ±0.15, sprint 26
for 8 s, stride pop 0.255/0.314, back diagonal 0.80, lateral 0.7888. Closed in pass 14:
row bank/waist/armOpen one-frame lag, dead runner stateSpeed/leanDeg eases, detach stale
local FOV state.
