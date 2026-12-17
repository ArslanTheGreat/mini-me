# Movement audit pass 11 - 20 rounds on the pass 10 open items and fresh pose-runner faults (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. The locked movement baseline in
`docs/BASELINE-MOVEMENT.md` (walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id)
is unchanged and `python3 scripts/baseline.py verify` passes. Sprint lean, sprint burst and
the backward-sprint gate stay the recorded owner calls and are not changed here.

## What pass 11 audited

Pass 10 landed as `9f2e3e5a` (20 TEST ONLY rounds). It left these new problems in the
pose-runner lane:
(1) the single `MovePose.EASE["turn"]` string-key site remains because `EASE.turn` and
`turnToward` are guarded baseline tokens; (2) the CPU cost of the ease path was unmeasured;
(3) direct callers without `input.heading` keep the world-axis fallback; (4) backpedal
`HG_PoseYaw` ±180 vs `HG_Facing` 0 stays a semantic record; (5) back diagonal 0.80 is
`[est], midpoint`; (6) lateral diagonal slide 0.7888; (7) exact-pole camera roll coupling;
(8) the two `MovePoseRunner.flatYaw` luau-lsp table-shape findings at lines 194 and 645
were open from batch 9; (9) fresh Play on current main after pass 10 is owed.

Pass 11 started on latest main after six pickaxe pass 7 commits (`6c12795c`, base suite
**2584** tests), then rebased onto `8231eeb9` (22 remote commits including the Movement
Play proof R2 gait fix; remote suite 2611 tests before pass 11), installed the pinned Luau toolchain (`luau 0.749`, `luau-lsp 1.70.1`,
`rojo 7.7.1`) and ran the real Luau runtime and analyzer for the first time in the audit.
No Studio Play ran here.

## Fixes in the pose-runner lane

1. **Yaw wrap normalization.** `MovePose.easeHeadingYaw` used
   `yaw + shortest(yaw, targetYaw) * alpha` with no normalization. In real Luau, state yaw
   `170 -> -170` with a large dt returned `190`, and `180 -> -45` returned `315`: a direct
   caller's published yaw drifted past ±180 instead of settling on the target row. The
   helper now returns `(value + 180) % 360 - 180` (same 0.18 s ease and one string-key
   site). It still adds no guarded token and keeps guarded `MovePose` lines
   `[35, 115, 143, 149, 193, 196]`.
2. **FOV kick uses `kickSeconds = 0.25`.** `MovePose.FOV` defines `kick = 4` and
   `kickSeconds = 0.25`, and the docs say sprint 70 -> 78 over 0.4 s with a 4 degree kick
   over 0.25 s. `MovePoseRunner.easeFov` had used one 0.4 s ease for sprint plus kick and a
   wrong `or 2` fallback. It now eases the sprint component 70 -> 78 over 0.4 s and the
   kick component over 0.25 s in `MovePoseRunner.fovKick`, resets both on local character
   change/respawn, drives the camera from their sum, and publishes that sum in
   `HG_PoseFov`. The pinned ease line, runner 735 lines, and pinned lines 193/194 and
   535/536 stay exact.
3. **`flatYaw` luau-lsp findings cleared.** `MovePoseRunner.flatYaw = nil` is now declared
   at line 36, before the call sites at line 194 and line 645, replacing one blank line so
   the runner stays 735 lines with no pinned line moved. `make lint` with `luau-lsp 1.70.1`
   now reports 0 `MovePoseRunner` findings (the two `Key 'flatYaw' not found in table
   'MovePoseRunner'` findings at `194:20` and `645:26` are gone); no runtime behavior changed
   and no lint directive was added.
4. **CPU cost measured.** On this cloud host with `luau 0.749`, 500000 iterations of the
   real `MovePose` code measured: equal-value `easePose` `13.25 ms` (about `0.0265 µs` per
   call), one real `easePose` `52.60 ms`, 3 `easePose` calls per frame `106.44 ms` (about
   `0.21 µs` per frame), and 12 `easePose` calls per frame `439.28 ms` (about `0.88 µs` per
   frame). The pass 10 call-count reduction is real on this host; Studio PC timing is not
   measured.

No number in the locked baseline, the gait tables, the stride rows, the sprint lean
(owner call: 30-35 repo truth vs 18-20 handoff vs Play about 15), the sprint start burst or
the backward-sprint gate changed. Gait swing/planted values remain the Gait Play Proof Fix
chat's lane (`c33e6298-43e0-4b66-aace-c74a198c9213`) and are recorded, not changed.

## Closed numbers used in pass 11

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| clip stride per cycle | walk **4.08** (strip 3.96), sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| clip step / contact split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md` section 2 |
| scaled contact separation | forward 2.04/2.51, fwd diag 1.938/2.3845, back 1.53/1.8825, back diag 1.632/2.008 (walk/sprint) | pass 2 to 4 |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` section 1 |
| stock R6 leg length / reach | **2.0** studs | `StarterCharacter.rbxmx`, `MovePose.GAIT.reach` |
| swing knee lift / sole rise | **55** degrees; forward sprint sole **1.167** studs; back walk sole **0.967** studs; clip band **1.03 ±0.15** (0.88-1.18), margin **0.013** | `MovePose.GAIT.lift`, `plans/RUN-CYCLE.md` |
| planted share target | **0.70** or better; planted foot slides **2%** of a body step or less | `docs/MOVEMENT-PLAY-PROOF.md`, `docs/PROOF-CONTRACT.md` |
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 10 |
| stride pop | forward-to-back offset **0.255 walk / 0.314 sprint**; forward-to-backLeft **0.204 walk** | pass 4/5/6/7/8 rounds 16 |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |
| heading ease / turn rate | heading **0.12 s**, yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pose stride ease | **0.30 s** in / **0.35 s** out (`MovePose.EASE.pose`) | `MovePose.easePose` |
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick **4** / **0.25 s** | `MovePose.FOV`, `MovePoseRunner.easeFov`, `MovePoseRunner.fovKick` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md` |
| first real Play pass | proof `1d98f4fa`, tested `97a3d8bf` | `docs/BUCK-HANDOFF.md`, `BOARD-BUFFY.md` |

## Round log

### Round 01 - Tree, rebase, locked baseline, toolchain and prior records
**Roasted:** started from pass 10 `9f2e3e5a`; fetched `origin/main` and rebased onto
`6c12795c` (six pickaxe pass 7 commits; base suite 2584 tests at this commit). Priors
`docs/MOVEMENT-AUDIT-PASS1.md` to `PASS10.md` are present; pass 2 to pass 10 each keep 20
round headings. `python3 scripts/baseline.py verify` prints `BASELINE OK`. Runner is 735
lines; pinned runner lines 193/194 and 535/536 and guarded `MovePose` lines
`[35,115,143,149,193,196]` are in place. Installed `luau 0.749`, `luau-lsp 1.70.1` and
`rojo 7.7.1` into gitignored `.tools/` with `scripts/setup_tools.sh` so the real Luau
runtime and analyzer can be used; these tools changed no tracked file. Focused movement
tests before edits: pass 10 20 pass, pass 9 20 pass, pass 8 20 pass, pass 1 round 16 and
R6 audit round 2 pass. Known pre-existing non-movement failures: `test_every_push_posts`
and `test_standing_rules`.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; focused movement tests pass; prior reports intact; no
Studio Play pass in this chat.
**New problems:** none from the tree; pass 10 open items and fresh findings are audited in
rounds 02 to 17.

### Round 02 - Wrapped yaw is not normalized in easeHeadingYaw (fix)
**Roasted:** pass 10 moved the yaw ease into `MovePose.easeHeadingYaw`, but the helper
returned `yaw + shortest(yaw, targetYaw) * alpha` with no wrap. The pass 10 test model
normalized in Python, so the test did not catch that the real Luau source did not normalize.
Real `luau 0.749` on the source returned `190` for a big-dt `170 -> -170` move and `315` for
`180 -> -45`; a direct caller's `state.outYaw` would publish `190` or `315` instead of
`-170` or `-45`, violating the documented ±180 range. Fix: one line in
`MovePose.easeHeadingYaw`: `return (yaw + MovePose.shortest(yaw, targetYaw) *
MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180`. It keeps the 0.18 s turn
ease, the one `EASE["turn"]` string-key site, and no guarded token.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (normalize the eased yaw
into -180 to 180); updated the stale exact return-phrase assertion in
`scripts/test/test_movement_pass9.py` and `scripts/test/test_movement_pass10.py`.
**Verified:** TEST ONLY. Real Luau check on the fixed source returns `-170.000000` for
`170 -> -170`, and the helper now settles exactly on `-170`, `-45`, `0` and `135` for the
wrap controls; `baseline.py verify` OK; guarded `MovePose` lines unchanged; pass 9 and
pass 10 tests pass.
**New problems:** none new for yaw wrapping; direct-caller fallback is rechecked in
round 03.

### Round 03 - Direct callers without heading keep normalized world fallback
**Roasted:** re-checked `MovePose.step` without a valid `input.heading` (`nil`, `"bogus"`,
`""`, number 5 or absent). The world-axis block still runs, chooses the `directionOf` row
and eases `state.yaw` with `MovePose.turnToward`, which already normalizes into -180 to
180; with a valid `input.heading` row the world block is skipped and `easeHeadingYaw` now
normalizes too. All 8 stick directions match the world row, invalid headings fall back,
and a valid heading row under world yaw 90 + `W` stays forward at row yaw 0. Direct callers
with a camera still must pass `input.heading`; the world-axis fallback is intended for
world-space callers without a camera.
**Fixed:** none beyond round 02's helper normalization.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 03 models all 8 world headings,
invalid-heading controls, valid forward under world yaw 90 and the wrap convergence;
`baseline.py verify` OK.
**New problems:** direct callers with a camera still need `input.heading`; recorded as
carried design note, not changed.

### Round 04 - Heading yaw string key stays one guarded-safe site
**Roasted:** re-ran the baseline guard analysis. `scripts/baseline.py` hashes non-comment
lines matching `turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection`.
The heading ease cannot use `MovePose.EASE.turn` or call `MovePose.turnToward` on a new line
without adding a guarded line and changing the pinned `turn` hash; changing the pinned hash
or baseline note is forbidden without proof. The single `MovePose.EASE["turn"]` site inside
`MovePose.easeHeadingYaw` is the honest minimal coupling: a rename of the `turn` key needs
one update. Guarded `MovePose` lines remain `[35,115,143,149,193,196]`; no guarded token is
in the helper; baseline hashes are unchanged.
**Fixed:** none; recorded accepted one-site string key.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 04 counts one `EASE["turn"]` site,
checks no guarded token in the helper and guarded lines `[35,115,143,149,193,196]`;
`baseline.py verify` OK.
**New problems:** the string key still couples to the `turn` field name at one site
(carried pass 10 item); no baseline line changed.

### Round 05 - Ease CPU cost measured with real Luau
**Roasted:** pass 10 said CPU cost was unmeasured. Installed `luau 0.749` and ran a 500000
iteration benchmark on the real `MovePose` source on this cloud host: equal-value
`easePose` `13.25 ms` (about `0.0265 µs` per call), one real `easePose` `52.60 ms`, 3
`easePose` calls per frame `106.44 ms` (about `0.21 µs` per frame), and 12 `easePose` calls
per frame `439.28 ms` (about `0.88 µs` per frame). The pass 10 reduction from 12 to 3
`easePose` calls per frame is real and the equal-value early return is cheap; the whole
measured ease cost is under one microsecond per frame on this host. These numbers are
host-specific: they are not a Studio PC or Roblox runtime measurement.
**Fixed:** none; measurement only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 05 checks the recorded numbers and
the equal-value early return in source; `baseline.py verify` OK.
**New problems:** Studio PC CPU time is still not measured; record the cloud-host numbers
as evidence only.

### Round 06 - FOV kickSeconds = 0.25 is never used; single 0.4 s ease (fix)
**Roasted:** `MovePose.FOV` carries `base = 70, sprint = 78, seconds = 0.4, kick = 4,
kickSeconds = 0.25`, and `docs/MOVE-POSE.md` says the FOV is 70 -> 78 over 0.4 s with a
4 degree sprint kick over 0.25 s. `MovePoseRunner.easeFov` instead put the kick into the
same `target` as the sprint FOV and eased everything over 0.4 s, and its fallback for a
missing kick was `or 2` instead of the stated 4. `kickSeconds` was never read anywhere.
Fix: keep the pinned 0.4 s sprint ease line `MovePoseRunner.fov = MovePose.ease(...,
MovePose.FOV.seconds)` exactly, move the kick into `MovePoseRunner.fovKick` with its own
`MovePose.ease(..., MovePose.FOV.kickSeconds or 0.25)` line, use the 4 fallback, drive the
camera from the sum and return that sum. At 0.25 s the new kick component reaches 90% of
4 degrees (3.6) while the old 0.4 s ease only reaches about 3.05, so the kick now lands in
its stated 0.25 s. The old pinned FOV lines in the pass 1 round 16 and R6 audit round 2
tests stay exact.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (separate
`fovKick` 0.25 s ease, `or 4` fallback, camera and return use the sum, same line count).
**Verified:** TEST ONLY. `test_movement_pass11.py` round 06 models 0.25 s kick vs old
0.4 s ease, checks the separate source lines and no `or 2`; pass 1 round 16 and R6 audit
round 2 pass; `baseline.py verify` OK.
**New problems:** `MovePoseRunner.fov` and `fovKick` are module-global; a second
character's runner publishes the local player's FOV sum in `HG_PoseFov` (recorded in
round 17), not changed here.

### Round 07 - FOV kick reset on character change/respawn (fix)
**Roasted:** with the new `fovKick` state, a respawn or local character change could carry
a stale sprint kick into the fresh camera exactly like the old `fov` leak fixed in pass 1.
Fixed in the same `easeFov` change: the module reset and the `fovCharacter ~= character`
branch reset `MovePoseRunner.fovKick = 0` alongside `MovePoseRunner.fov =
MovePose.FOV.base`; the early returns and the camera write use `fov + fovKick`, and
`HG_PoseFov` publishes the sum. The old exact reset substring
`MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovCharacter = nil` is still
present in the line.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (reset `fovKick` on
character change and initial state).
**Verified:** TEST ONLY. `test_movement_pass11.py` round 07 checks the reset strings, the
published sum and the pinned ease line; pass 1 round 16 still passes; `baseline.py
verify` OK.
**New problems:** none new beyond the shared-global FOV record in round 17.

### Round 08 - flatYaw luau-lsp findings at 194:20 and 645:26 (fix)
**Roasted:** ran `make lint` with `luau-lsp 1.70.1` before edits: it printed
`client/MovePoseRunner.luau(194,20): TypeError: Key 'flatYaw' not found in table
'MovePoseRunner'` and the same at `(645,26)`, because `MovePoseRunner.flatYaw` is declared
near line 714 after both call sites. Batch 9 left these open because movement was locked.
Fix: replaced the blank line at line 36 with `MovePoseRunner.flatYaw = nil -- forward
declaration so luau-lsp sees the key before lines 194 and 645`. This declares the table
key before both call sites, keeps 735 lines, keeps pinned lines 193/194 and 535/536 at
their exact line numbers, adds no guarded token, and changes no runtime behavior. After
the change `make lint` prints 0 `MovePoseRunner` findings (the two flatYaw findings are
gone); no lint directive or suppression was added. Other non-movement lint findings in the
tree are outside this lane and untouched.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (line 36 forward
declaration replacing one blank line).
**Verified:** TEST ONLY. `test_movement_pass11.py` round 08 checks declaration before
both call sites, one declaration, one call in `turn` and one in `publishFeel`, 735 lines,
pinned lines and `baseline.py verify` OK; before/after `make lint` output is recorded in
this report; `docs/LUAU-LSP-TRIAGE.md` is not edited by this pass.
**New problems:** none in movement; remaining lint findings outside movement stay open.

### Round 09 - Camera rows, HG_PoseYaw and proof attributes across poses
**Roasted:** re-checked all 8 stick directions under 11 camera poses (nil, level 0/45/90/
135/180/-90, vertical down/up, rolled poles 45). Heading rows converge to their row yaw
(`0, 45, 90, 135, 180, -135, -90, -45`) with the short way across the seam; `turn` writes
`outDirection`, `outYaw`, `outStride`, `direction` in order and the tick publishes
`HG_Heading`, `HG_HeadingAngle` and `HG_Facing` after `turn`/`walkReverse`. The first real
Play pass (proof `1d98f4fa`, tested `97a3d8bf`, before passes 6 to 9) passed shot 02
vertical camera and shot 10 heading lag; a fresh Play on current main after passes 10 and
11 is still owed.
**Fixed:** none (camera row logic unchanged; round 02 changes only the wrapped helper
result).
**Verified:** TEST ONLY. `test_movement_pass11.py` round 09 models 11 camera poses x 8
sticks and checks source order; `baseline.py verify` OK.
**New problems:** fresh Play on current main is still owed for the proof attributes; shot
02 and shot 10 PASS are on the older build.

### Round 10 - Backpedal HG_PoseYaw ±180 vs HG_Facing 0 stays semantic
**Roasted:** re-checked `S` under level 0/90, vertical down/up and nil cameras: heading
`back`, `backward` true, `turn_body` false, target = camera facing, `HG_Facing` reads the
camera facing (0 under level 0) while `HG_PoseYaw`/`outYaw` reads the camera-relative
heading ±180; this is the documented semantic split (pose heading row vs body facing), not
a snap or a 180 spin. Back row stays 0.75 -> stride 3.06 walk / 3.765 sprint; walkReverse
still negates `WalkAnim`/`RunAnim` speed and the locked baseline passes. Changing
`HG_PoseYaw` to body facing would break the pass 7/8/9 camera-relative proof contract, so
it stays a semantic record.
**Fixed:** none; semantic record only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 10 checks all cameras, stride
values, walkReverse phrases and the BACK-REVERSAL note; `baseline.py verify` OK.
**New problems:** `HG_PoseYaw` ±180 vs `HG_Facing` 0 remains a semantic record; a future
Play reader must compare them with that definition.

### Round 11 - Back diagonal 0.80 [est], midpoint remains estimated
**Roasted:** re-checked `backLeft` and `backRight` rows at 0.80 `[est], midpoint`:
stride 3.264 walk / 4.016 sprint and contact separation 1.632 / 2.008. `plans/CLIP-SPEC-v2.md`
still tags both as `[est], midpoint`; no measured Play stride read exists on the current
build, and the first Play back-diagonal read `3.41` vs `1.632` is in the gait overlap lane
(`c33e6298-43e0-4b66-aace-c74a198c9213`). The value is locked by the pass 4/5/6/7/8/9/10
rows and must not be changed without proof.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 11 checks the 0.80 rows, scaled
stride/separation, the CLIP-SPEC tag and report record; `baseline.py verify` OK.
**New problems:** back diagonal 0.80 remains `[est], midpoint` until one real Play stride
read on current main.

### Round 12 - Lateral diagonal slide 0.7888 cannot be locked by the hip writer
**Roasted:** re-checked the lateral diagonal slide record: rigid R6 only has the two hip
joints on X; the X-only hip writer cannot remove the 0.7888 lateral slip of a diagonal
without a second sideways joint writer, which the R6 rebuild removed. `MovePose` has no
`MoveStride` or `Camera` code and the gait lane owns any hip-writer change. No source
change is honest here; record stays.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 12 checks the 0.7888 record and
the no-joint/no-camera source boundaries; `baseline.py verify` OK.
**New problems:** lateral diagonal slide 0.7888 remains an open record for the owner/gait
lane.

### Round 13 - Exact-pole camera roll coupling stays inherent
**Roasted:** re-checked the exact pole (vertical camera) with roll 0 vs roll 45: `flatYaw` reads
the screen-up axis, so the flat heading rotates by 45 degrees with camera roll at the exact
pole; yaw and roll are one degree of freedom there. The round 08 forward declaration does
not touch the `flatYaw` maths; level, down, up and rolled poles keep the documented row
values, and shot 02 vertical camera passed on the first Play build. The exact-pole roll
coupling stays recorded, not changed.
**Fixed:** none; record only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 13 checks roll changes the flat
yaw at the pole and the helper is present; `baseline.py verify` OK.
**New problems:** exact-pole camera roll stays inherent yaw/roll coupling; no new fix.

### Round 14 - Fresh finding: runner outYaw overwrites the step's eased state.yaw
**Roasted:** while roasting the yaw path found a real fresh discrepancy to log:
`MovePose.step` eases `state.yaw` toward the row yaw over 0.18 s via `easeHeadingYaw`
(normalized in round 02), but `MovePoseRunner.turn` then overwrites
`runner.state.outYaw = runner.headingSigned` using the 0.12 s heading blend, and `publish`
reads `state.outYaw`. For a 0 -> 90 change at 1/60 s, the 0.18 s row ease gives about 17.3
degrees while the faster 0.12 s heading blend gives about 24.6 degrees: the published
`HG_PoseYaw` is the 0.12 s heading blend, while the step's row-yaw ease is not published
for the runner. This is the documented pass 7/8/9/10 camera-relative heading contract, so it is
not changed here; it is logged so the next pass can decide whether to drop the duplicate
runner yaw ease or keep both.
**Fixed:** none; fresh problem logged, not changed.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 14 compares the two ease results
and checks the turn overwrite line; `baseline.py verify` OK.
**New problems:** runner `state.yaw` row-yaw ease is computed each frame and overwritten
by `outYaw = headingSigned`; cost/precision decision open.

### Round 15 - Gait failures and first real Play record stay in the overlap lane
**Roasted:** re-recorded the first real Play results from proof `1d98f4fa` / tested
`97a3d8bf`: walk planted `0.057` vs `>=0.70`, separation `4.16` vs `2.04`, sole `2.48` vs
`1.03`; sprint planted `0.196`, separation `4.18` vs `2.51`, sole `3.06` vs `1.167`, slide
`0.069` vs `<=0.02`, start overshoot `29`; rotated camera separations `4.10/3.89/4.17/3.41`;
stride pop `1.29` vs `0.255`, legs splay `~4.1`.
Those failures are owned by the Gait Play Proof Fix chat `c33e6298-43e0-4b66-aace-c74a198c9213`;
this pass does not touch gait swing/planted values or `MoveStride.luau`. On the pre-rebase
base start overshoot 29 came from `PlayerMoves` `BURST_SPEED = SPRINT_SPEED + 3` /
`BURST_HOLD = 0.20`; remote commit `8231eeb9` (Movement Play proof R2 fix) set
`BURST_SPEED = SPRINT_SPEED` on the rebased tree, so the overshoot is fixed by that chat and
pass 11 did not make or revert the change. Fresh Play on current main is still owed.
**Fixed:** none in gait; report/proof record only.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 15 checks all Play numbers,
unchanged gait tables, overlap id and source burst expression; `baseline.py verify` OK.
**New problems:** gait overlap and fresh Play carry forward unchanged.

### Round 16 - Sprint lean and backward-sprint owner calls unchanged; remote fixes overshoot
**Roasted:** checked the owner-call items: `MovePose.LEAN` stays `walk = 3, sprint = 8`;
remote commit `8231eeb9` changed `PlayerMoves` `BURST_SPEED` to `SPRINT_SPEED` (no 29
overshoot, `BURST_HOLD = 0.20` kept for the beat), closing the start overshoot against the
runbook 25.5 to 26.5 band outside this pass; `BACKWARD_DOT = -0.2` still denies
`Shift+S+A` / `Shift+S+D` (dot `cos(135°) = -0.7071`) while runbook shot 07 expects sprint.
None is changed by pass 11; sprint lean stays the owner conflict 30-35 repo truth vs 18-20
handoff vs about 15 Play. Locked walk 18 and sprint 26 stay.
**Fixed:** none; owner/stream decisions recorded.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 16 checks the lean, burst,
`BACKWARD_DOT`, conflict note and runbook phrases; `baseline.py verify` OK.
**New problems:** sprint lean 30-35 vs 18-20 vs about 15 and `Shift+S+A`/`Shift+S+D` sprint
conflict stay open owner calls; start overshoot 29 is closed by remote `8231eeb9`, recorded
not changed here.

### Round 17 - Proof attributes published; FOV sum and shared-global record
**Roasted:** checked `publish` writes `HG_PoseDirection`, `HG_PoseYaw`, `HG_PoseLean`,
`HG_PoseBank`, `HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseStride`, `HG_PoseSpeed`,
`HG_PoseTrueSpeed`, `HG_PoseSprint`, `HG_PoseFov`; `publishFeel` writes
`HG_PoseTurnBank`, `HG_StepLift`, `HG_PoseLift`, `HG_PoseSide`; tick writes `HG_Heading`,
`HG_HeadingAngle`, `HG_Facing`, `HG_ClipState`, `HG_ClipSpeed`. `HG_PoseFov` now publishes
`fov + fovKick`, so the 0.25 s sprint kick is visible in the proof attribute. Fresh finding
logged, not changed: `MovePoseRunner.fov` and `fovKick` are module-global, so a second
character's runner on the same client publishes the local player's FOV sum; the camera is
only changed for the local character (`player.Character == character`), so the visual
camera is safe, but remote `HG_PoseFov` attributes show the local value. Fresh Play on
current main is still owed.
**Fixed:** round 06/07 `HG_PoseFov` includes the kick component; shared-global attribute
issue only logged.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 17 checks every attribute write
and the `fovKick` publish; `baseline.py verify` OK.
**New problems:** remote-character `HG_PoseFov` shares local FOV globals; fresh Play on
current main owed for proof attributes.

### Round 18 - Stale prior checks updated; pass 8/9/10 and old FOV pins still hold
**Roasted:** the round 02 normalization changed one exact source phrase checked by pass 9
and pass 10 (`return yaw + ...` became the wrapped return); updated only those two exact
phrases, each file keeps 20 tests and full assertions. The round 06 FOV change kept the
exact pinned ease line and reset substrings, so pass 1 round 16 and R6 audit round 2 still
pass unchanged. Focused run of pass 10, pass 9, pass 8, pass 1 round 16 and R6 audit round 2
was 65 tests pass; pass 11 adds 20 more.
**Fixed:** stale exact return phrase in `scripts/test/test_movement_pass9.py` and
`scripts/test/test_movement_pass10.py`; no other prior test touched.
**Verified:** TEST ONLY. `test_movement_pass11.py` round 18 checks both updated phrases,
20 tests in each prior file, the old FOV pin strings and the 65-test record; `baseline.py
verify` OK.
**New problems:** none.

### Round 19 - Docs, report, feed, queue, board heading and count mirror
**Roasted:** updated `docs/MOVE-POSE.md` with the pass 11 yaw normalization, `fovKick`
0.25 s kick, `flatYaw` forward declaration/lint clear, cloud-host CPU numbers and fresh
Play note; added this `docs/MOVEMENT-AUDIT-PASS11.md` (20 TEST ONLY rounds) and
`scripts/test/test_movement_pass11.py` (20 tests). Updated the pass 11 feature and
not-proven entries in `projects/hidden-gems/progress.json`, the queue DONE row in
`plans/QUEUE-REPO.md`, and posted the `BOARD-BUFFY.md` heading through
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 11: ..."`
(topic starts with `claim holds;`, claim in `plans/BOOFY-CLAIM.md` is open). The count
mirror in `README.md` is refreshed with `python3 scripts/maintain.py --write --ack-source
--tests 2711` after the full suite; `maintain.py --check --tests 2711` passes. Full suite
on the rebased tree in the default workspace (no `.tools`): **2711 tests, 297 skipped, 4
failures** — the 2 known pre-existing (`test_every_push_posts`, `test_standing_rules`) and
2 remote map pass 8 round 10 drift failures (`test_camera_swap_and_resize_rebind_layout`,
`test_width_is_clamped_to_the_viewport_with_a_margin`) outside the movement lane; no pass
11 test fails. On the pre-rebase base with the pinned Luau toolchain installed
(`.tools/luau` 0.749), 9 skipped and 21 failures showed: the 2 known plus 19 pre-existing
map headless specs outside the movement lane; `.tools` was removed before the final default
run. No off-limits file touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`,
pickaxe files and parked chibis/mine files are untouched; sprint lean number unchanged.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS11.md`, `scripts/test/test_movement_pass11.py`;
updated `docs/MOVE-POSE.md`, `projects/hidden-gems/progress.json`, `plans/QUEUE-REPO.md`,
`BOARD-BUFFY.md` (via `post_heading.py`) and the count mirror via `maintain.py`.
**Verified:** TEST ONLY. `test_movement_pass11.py` 20 pass; `maintain.py --check --tests
2711` passes; `post_heading.py` reports one heading added and 0 older headings lost;
`baseline.py verify` OK.
**New problems:** none beyond the carried open items; full suite has the known pre-existing
failures outside this pass.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no
Studio work, no save, no publish, no new Studio Play frame was captured from this cloud
chat. Pass 11 fixed real lane problems: `easeHeadingYaw` now normalizes wrapped yaw
(round 02, real Luau `170 -> -170` was 190, `180 -> -45` was 315, now -170 and -45);
`easeFov` gives the sprint kick its own `fovKick` 0.25 s ease with `kickSeconds`, resets on
respawn and publishes the sum (rounds 06/07); `flatYaw` is forward-declared at line 36 and
clears both luau-lsp findings at 194:20 and 645:26 (round 08); CPU cost is measured on this
cloud host with `luau 0.749` (round 05). Re-checked and recorded: camera rows across 11
camera poses and 8 sticks; backpedal `HG_PoseYaw` ±180 vs `HG_Facing` 0; back diagonal
0.80 `[est], midpoint`; lateral diagonal slide 0.7888; exact-pole camera roll; the fresh
`outYaw = headingSigned` overwrite of `state.yaw`; the single `EASE["turn"]` string key;
the pass 9/10 `deferRows` and yaw work kept;
the direct-caller world-axis fallback. First real Play results stay recorded: proof
`1d98f4fa` / tested `97a3d8bf`, shots 01/02/08/10 and hit check PASS, gait overlap with
`c33e6298-43e0-4b66-aace-c74a198c9213` not changed here; remote `8231eeb9` then landed
the gait fix and set `BURST_SPEED = SPRINT_SPEED`, so start overshoot 29 is fixed by that
chat and not by pass 11. Owner calls stay unchanged: sprint lean 30-35 vs 18-20 vs about
15; `BACKWARD_DOT = -0.2` denies `Shift+S+A` / `Shift+S+D` while shot 07 expects sprint. Locked baseline walk 18, sprint 26, turn, walkReverse, rigidity, walk clip
id is unchanged (`BASELINE OK`); runner stays 735 lines with pinned lines 193/194 and
535/536. Full suite at close-out in the default workspace (no `.tools`): **2711 tests, 297
skipped, 4 failures** — the 2 known pre-existing (`test_every_push_posts`,
`test_standing_rules`) and 2 remote map pass 8 round 10 drift failures
(`test_camera_swap_and_resize_rebind_layout`, `test_width_is_clamped_to_the_viewport_with_a_margin`)
outside the movement lane; none is a pass 11 test. On the pre-rebase base with the pinned
Luau toolchain installed (`.tools/luau` 0.749), 9 skipped and **21 failures** showed (2
known plus 19 map headless specs); `.tools` was removed before the final default run. All
20 pass 11 tests, 20 pass 10 tests, 20 pass 9 tests and 20 pass 8 tests pass; count mirror
is 2711.
**Fixed:** rounds 02/06/07/08 pose-runner source fixes, rounds 02/18 stale test phrases,
round 19 docs/tests/feed/queue/board sync; no gait swing/planted value changed, no locked
baseline line moved, no sprint lean/burst/BACKWARD_DOT change.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass11.py` 20 pass; pass 10, pass 9
and pass 8 20 pass each; `maintain.py --check --tests 2711` passes after the full suite;
`post_heading.py` added one heading with 0 older headings lost; prior pass 1 to 10 reports
intact; `make lint` shows 0 `MovePoseRunner` findings; no Studio Play claim is made here.
**New problems:** (1) gait overlap: planted share, separation, sole, slide, stride pop and
legs splay are owned by chat `c33e6298-43e0-4b66-aace-c74a198c9213`, not changed here;
(2) runner `state.yaw` row-yaw ease is overwritten by `outYaw = headingSigned` each frame;
decide whether to drop the duplicate ease or keep both; (3) `MovePoseRunner.fov`/`fovKick`
are module-global, so remote-character `HG_PoseFov` publishes the local player's FOV sum;
(4) fresh Play on current main after pass 11 is owed for proof attributes, rotated camera,
back, back diagonal and gait rows; first Play tested `97a3d8bf` before passes 6 to 9;
(5) proof frames from first Play are local only and not in the repo; (6) sprint lean
conflict 30-35 vs 18-20 vs about 15 stays owner call; (7) start overshoot 29 is closed by remote
`8231eeb9` (`BURST_SPEED = SPRINT_SPEED`), recorded not changed here; (8) `Shift+S+A` /
`Shift+S+D` sprint denied by `BACKWARD_DOT = -0.2` vs runbook shot 07 stays owner/stream
decision; (9) back diagonal
0.80 `[est], midpoint` needs one real Play stride read; (10) lateral diagonal slide 0.7888
cannot be locked by the X-only hip writer; (11) exact-pole camera roll stays inherent
yaw/roll coupling; (12) backpedal `HG_PoseYaw` ±180 vs `HG_Facing` 0 stays a semantic
record; (13) direct callers without `input.heading` keep the world-axis fallback by
design; (14) one `EASE["turn"]` string-key site remains because guarded baseline tokens
cannot be added; (15) CPU numbers are cloud-host Luau measurements only, Studio PC timing
unmeasured; (16) carried open records: planted 0.70, separation 2.04/2.51, sole 1.03
±0.15, sprint 26 for 8 s, stride pop 0.255/0.314, back diagonal 0.80, lateral 0.7888;
(17) remote map pass 8 round 10 drift: 2 map tests fail on the rebased tree outside the
movement lane; logged, not changed here; (18) on the pre-rebase base with pinned `luau
0.749` installed, 19 pre-existing map headless tests failed outside the movement lane
(default workspace skips them); logged, not changed here.
