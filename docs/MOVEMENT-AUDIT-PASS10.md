# Movement audit pass 10 - 20 rounds on the pass 9 new problems and the first real Studio Play results (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. The locked movement baseline in
`docs/BASELINE-MOVEMENT.md` (walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id)
is unchanged and `python3 scripts/baseline.py verify` passes. Sprint lean stays the recorded
owner conflict and is not resolved here.

## What pass 10 audited

Movement audit pass 9 landed as `efbd5a5e` (20 TEST ONLY rounds). It logged these new problems:
(9) direct callers of `MovePose.step` without `input.heading` use the world-axis fallback;
(10) `MovePose.step` eases the five direction rows and `MovePoseRunner.turn` eases them again
from the captured pre-step values, so the runner does two ease computations per frame;
(11) `turn` runs four extra `easePose` calls every frame for rows that are all zero today,
with CPU cost unmeasured; (12) `state.yaw` reads the turn ease with a string key
`MovePose.EASE["turn"]` to keep the guarded token off new lines, so a rename of the `turn`
key must update that key too; (13) the proof attributes still need a real Play look; (14) the
proof camera/nameplate frames were still owed.

Pass 10 also accounts for the first real Studio Play pass (Local Part proof commit
`1d98f4fa`, tested `97a3d8bf`, before passes 6 to 9; 11 shots x 5 frames, 0 console errors,
frames local only under `captures/movement-play-proof-r2/`):
- **PASS**: shot 01 camera/nameplate, shot 02 vertical camera, shot 08 strafe, shot 10 heading
  lag, and the pickaxe HIT check (PickaxeHit accepted at 7.7 studs, one click = one hit at
  contact frame 7, MineStr 0 -> 1, INTACT -> CRACKED, duplicate ignored).
- **FAIL (gait lane, overlap)**: walk planted `0.057` vs `>=0.70`, separation `4.16` vs `2.04`,
  sole `2.48` vs `1.03`; sprint planted `0.196`, separation `4.18` vs `2.51`, sole `3.06` vs
  `1.167`, slide `0.069` vs `<=0.02`, start overshoot `29`; rotated camera separations
  `4.10/3.89/4.17/3.41` vs `2.04/1.53/1.938/1.632`; back `4.18` vs `1.53`; back diagonal
  `3.41` vs `1.632` and `Shift+S+A` / `Shift+S+D` did not sprint; stride pop reads wrong
  (`1.29` studs jump vs `0.255`, legs splay `~4.1`).
- **Running in another chat**: Gait Play Proof Fix, chat id
  `c33e6298-43e0-4b66-aace-c74a198c9213`, owns the gait swing, planted share, separation,
  sole, slide and stride-pop values right now. This pass does not touch those values or
  `MoveStride.luau`; the overlap is recorded.

Pass 10 fixes in the pose-runner lane only:
1. `MovePose.step` no longer eases `state.yaw` toward the world direction when a valid
   `input.heading` row is supplied. Before this, camera yaw 90 + `W` from yaw 0 eased toward
   world 90 and then back toward row 0 on the same frame, giving two eases and a wrong
   transient of about 6.7 degrees on frame 1. The world-axis block still runs for direct
   callers and invalid headings.
2. The heading yaw ease key now has one helper site, `MovePose.easeHeadingYaw`, so the string
   key `MovePose.EASE["turn"]` lives on one line instead of inside the step body. The helper
   sits after the last guarded `MovePose` line and adds no guarded token.
3. The runner passes `deferRows = true` on its existing `MovePose.step` call line; `step`
   skips the five direction row eases for the runner, while direct callers still get the
   single step ease. `MovePoseRunner.turn` stays the one same-frame row ease from captured
   pre-step values.
4. The four zero-row angle re-eases in `MovePoseRunner.turn` now skip the `easePose` call
   when both the target and the captured value are zero. Nonzero rows still ease at the
   0.30 s enter / 0.35 s leave rate. `MovePose.easePose` also returns early when
   `current == target`. For the current all-zero direction rows the runner drops from 12
   `easePose` calls per frame to 3 (`leanSpeed`, `outLean`, `stride`); the CPU time itself
   was not measured because no Luau runtime is present here.
5. Direct callers without `input.heading` keep the documented world-axis fallback and now
   ease yaw once. Two stale pass 9 source-phrase checks and one stale pass 8 phrase check
   were updated without loosening their checks. No baseline line or locked number changed.

No number in the locked baseline, the gait tables, the stride rows or the sprint lean changed.
Sprint lean stays untouched (owner call: 30-35 repo truth vs 18-20 handoff vs Play measured
about 15).

## Closed numbers used in pass 10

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
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 8 |
| stride pop | forward-to-back offset **0.255 walk / 0.314 sprint**; forward-to-backLeft **0.204 walk** | pass 4/5/6/7/8 rounds 16 |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |
| heading ease / turn rate | heading **0.12 s**, yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pose stride ease | **0.30 s** in / **0.35 s** out (`MovePose.EASE.pose`) | `MovePose.easePose` |
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick 4 / 0.25 s | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md` |
| first real Play pass | proof `1d98f4fa`, tested `97a3d8bf` | `docs/BUCK-HANDOFF.md`, `BOARD-BUFFY.md` |

## Round log

### Round 01 - Tree, rebase, locked baseline and suite starting point
**Roasted:** started on `efbd5a5e`; fetched `origin/main` and rebased onto `842eb61e` (the
handoff records suite 2499 at this commit with the 2 known pre-existing failures). Priors
`docs/MOVEMENT-AUDIT-PASS1.md` to `PASS9.md` are present; pass 2 to pass 9 each keep 20 round
headings. `python3 scripts/baseline.py verify` prints `BASELINE OK`. Focused movement tests
before edits: pass 9 20 pass, pass 8 20 pass, pass 7 20 pass, pass 6 20 pass, pass 5 20 pass,
pass 4 20 pass, `test_move_pose` 31 pass, `test_move_pose_runner`, `test_backward_walk` 9 pass
(1 skipped); 111 tests pass in the first six-module batch. Runner is 735 lines; pinned
runner lines 193/194 and 535/536 and guarded `MovePose` lines [35,115,143,149,193,196] are in
place. Known pre-existing non-movement failures: `test_every_push_posts` and
`test_standing_rules`.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; focused movement tests pass; prior reports intact; no
Studio Play pass in this chat.
**New problems:** none from the tree; pass 9 problems and the first real Play results are
audited in rounds 03 to 15.

### Round 02 - Pass 9 angle rows and yaw ease re-verified
**Roasted:** re-read `MovePose.step` and `MovePoseRunner.tick`. The pass 9 capture on the
existing `runner.clip = clipState` line (`prevLean`, `prevBank`, `prevWaist`, `prevArmOpen`)
runs before `MovePose.step`; the existing step call line carries `heading = runner.heading`
and now `deferRows = true`; `MovePoseRunner.turn` still writes `state.direction = runner.heading`
and eases the four angle rows toward the current `strideRow`. Synthetic nonzero row control
under camera yaw 90 + `W` still targets the current heading row forward (4) on frame 1, not
the old world row left (8). Actual source rows stay zero over 240 frames on every camera and
stick direction. Pinned lines and guarded lines stay exact.
**Fixed:** none (pass 9 fix holds; the step call line adds the pass 10 defer flag).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 02 and `test_movement_pass9.py` pass;
`baseline.py verify` OK.
**New problems:** none new for row targeting; the double yaw ease and redundant row work are
fixed in rounds 03 to 06.

### Round 03 - Double yaw ease on a valid heading row (fix)
**Roasted:** pass 9 added the yaw ease in the `input.heading` override but left the guarded
world-axis block running first. With a valid heading row, `MovePose.step` eased `state.yaw`
toward the world `directionOf` yaw and then eased the moved value toward the row yaw on the
same frame. Camera yaw 90 + `W` from yaw 0 targets world 90 then row 0, so pass 9 frame 1 read
about 6.7 degrees instead of 0; a diagonal or back start read a wrong transient too. Fix:
line 194 now reads `if name and not (type(input.heading) == "string" and MovePose.ANGLES[input.heading]) then`,
so the world yaw block is skipped only when a valid heading row is supplied. Guarded lines
193 and 196 keep their exact text and line numbers, and the new condition adds no guarded
token. Invalid or absent heading still takes the world fallback. All 8 sticks under nil,
level, rotated, down/up and rolled-pole cameras now ease yaw once to the row yaw the short way.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (skip the world-axis yaw ease
when a valid `input.heading` row is present).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 03 compares the new single ease with
the old double-ease control and all camera poses; guarded lines [35,115,143,149,193,196];
`baseline.py verify` OK.
**New problems:** none new; the helper centralization is round 04.

### Round 04 - Heading yaw ease key has one helper site (fix)
**Roasted:** pass 9 logged the string key `MovePose.EASE["turn"]` inside the step override as
a rename coupling. Moving that literal into a local or helper with the token `EASE.turn` would
add a guarded line and change the baseline hash, so the string key must stay unguarded. Fix:
added `MovePose.easeHeadingYaw(yaw, targetYaw, dt)` after the last guarded line and after
`step`; it is the only line in `MovePose` that reads `MovePose.EASE["turn"]`, and the override
now calls `state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)`. A rename of the
`turn` key still needs one update, now at one site. The helper uses the locked 0.18 s turn
ease and `MovePose.shortest`, reaches 90% in 0.18 s, wraps the short way across the 180
degree seam and adds no guarded token.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (single `easeHeadingYaw`
helper site).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 04 checks one `EASE["turn"]` site,
the 0.18 s ease and no guarded token in the helper; `test_movement_pass9.py` stale phrase
updated to call the helper and still passes; `baseline.py verify` OK.
**New problems:** the string key still couples to the `turn` field name at that one site; no
guarded-token workaround was added.

### Round 05 - Runner defers five duplicate row eases in step (fix)
**Roasted:** pass 9 problem 10: `MovePose.step` eased `lean`, `bank`, `waist`, `armOpen` and
`stride` from the previous/world row, then `MovePoseRunner.turn` overwrote all five from the
captured pre-step values toward the current heading row. The visible result was one ease per
frame, but the runner paid for two ease computations. Fix: `MovePose.step` wraps the five row
eases in `if not input.deferRows then ... end`, and the existing runner step call line adds
`deferRows = true`. Direct callers without the flag keep the same single step ease. The
runner still captures `prevLean`/`prevBank`/`prevWaist`/`prevArmOpen` and `prevStride` before
step and re-eases once in `turn`. Runner stays 735 lines with pinned lines unchanged; no
guarded `MovePose` line moved because the wrap sits after line 196.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (deferRows guard around five
row eases) and `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (adds `deferRows = true`
on the existing step call line).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 05 models defer true (rows stay
untouched for turn) and defer false (direct caller eases once); `test_movement_pass9.py` pass;
`baseline.py verify` OK.
**New problems:** none new for duplicate row work; the zero-row turn calls are round 06.

### Round 06 - Zero-row turn re-eases skip easePose calls (fix)
**Roasted:** pass 9 problem 11: `MovePoseRunner.turn` runs four `easePose` calls every frame
for `lean`, `bank`, `waist` and `armOpen` even though all four rows are zero today. Fix: on
the existing single turn line, each row now uses a Luau if-expression that only calls
`MovePose.easePose` when the row target or the captured value is nonzero; when both are zero
it writes 0 without a call. Nonzero rows keep the 0.30 s enter / 0.35 s leave rates and the
same-frame target. With all zero rows the runner's `easePose` calls per frame drop from 12
(step 7 + turn 5) to 3 (`leanSpeed`, `outLean`, `stride`). The runner stays 735 lines; pinned
lines and baseline hashes stay unchanged. The CPU time is still unmeasured here; only the
call count is reduced and the math early-return is added in round 07.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (conditional nonzero
row re-eases on the existing turn line).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 06 checks the four conditional
strings, zero-to-zero no call, nonzero enter and leave controls, and zero rows across all
cameras; stale pass 9 exact phrases updated; `baseline.py verify` OK.
**New problems:** CPU cost remains unmeasured because no Luau runtime is present in this
chat; the extra branch comparisons on the turn line are the trade for skipping four calls.

### Round 07 - easePose equal-value early return and rate proof
**Roasted:** even with deferred step rows, other call sites can pass equal values (for example
`outLean` at rest). `MovePose.easePose` now returns `current` immediately when `current ==
target`, before the pose table lookup and math. The 0.30 s enter / 0.35 s leave rates, the
monotone approach and the no-overshoot property are unchanged; one synthetic tick still gives
one ease per frame from the captured value toward the current heading row.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (`easePose` equal-value early
return).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 07 checks equal values, enter/leave
rates, monotone approach and single same-frame ease; `baseline.py verify` OK.
**New problems:** none for the rate model.

### Round 08 - Direct callers without heading keep the world-axis fallback
**Roasted:** pass 9 problem 9 re-checked. Without a valid `input.heading` (`nil`, `"bogus"`,
`""`, number 5 or absent) `MovePose.step` uses the world-axis `MovePose.directionOf` row and
now eases `state.yaw` once toward it; with a valid row it skips the world block and eases once
toward the row yaw. This is the intended path for a world-space caller with no camera; a
caller with a camera must pass the camera-relative `heading` row. The two-line step header
comment still names `heading` and the fallback on the same two lines so no guarded line
moved. All 8 world stick directions and invalid-heading controls match the fallback; valid
forward under camera yaw 90 + `W` stays at row yaw 0 instead of moving toward world 90.
**Fixed:** none beyond round 03's valid-heading condition; fallback documented and verified.
**Verified:** TEST ONLY. `test_movement_pass10.py` round 08 and report `world-axis fallback`;
`baseline.py verify` OK.
**New problems:** direct callers with a camera still need to pass `input.heading`; recorded,
not changed.

### Round 09 - HG_PoseDirection and HG_PoseYaw camera poses same frame
**Roasted:** re-checked the pass 7/8 camera-relative proof attributes across all 8 sticks
under nil, level 0/45/90/135/180/-90, vertical down/up and rolled poles. `MovePoseRunner.turn`
writes `outDirection`, `outYaw`, `outStride`, `direction` in order and the tick writes
`HG_Heading`, `HG_HeadingAngle` and `HG_Facing` after `turn`/`walkReverse` and before publish,
so `HG_PoseDirection` and `HG_PoseYaw` agree with the eased heading row on the same frame.
The first real Play pass (proof `1d98f4fa`, tested `97a3d8bf`, before passes 6 to 9) recorded
shot 02-vertical-camera PASS and shot 10-heading-lag PASS, but those were on the older build;
a fresh Play on current main is still owed. `HG_PoseYaw` for backpedal stays ±180 against
`HG_Facing` 0 (semantic record only).
**Fixed:** none (camera row fix holds; Play status recorded).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 09 models every camera/stick and
checks source order and the recorded Play PASS names; `baseline.py verify` OK.
**New problems:** fresh Play on current main still needed for all proof attributes.

### Round 10 - HG_PoseStride scaled rows and rotated-camera Play record
**Roasted:** re-checked `MovePoseRunner.turn` stride re-ease from `prevStride` toward the
camera-relative row and `MoveStride` reading `HG_PoseDirection` (never `HG_PoseStride`). All
8 sticks under all camera poses converge to their kept rows (1.00/0.95/0.85/0.80/0.75). The
first real Play pass recorded rotated-camera contact separations `4.10/3.89/4.17/3.41` against
expected `2.04/1.53/1.938/1.632`; those were on tested `97a3d8bf` before passes 6 to 9, and
the size pattern belongs to the gait/hip-writer failure in the Gait Play Proof Fix chat
(`c33e6298-43e0-4b66-aace-c74a198c9213`). The stride tables stay locked at walk 4.08 /
sprint 5.02, reach 2.0, stance 0.5, lift 55; no gait value changed here.
**Fixed:** none (pass 6 stride row fix holds; Play numbers recorded with overlap).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 10 checks every camera/stick row,
`MoveStride` reads `HG_PoseDirection`, locked gait values, and the Play numbers in the
report; `baseline.py verify` OK.
**New problems:** rotated-camera separation Play read is blocked on the gait fix and a fresh
Play pass; overlap with `c33e6298-43e0-4b66-aace-c74a198c9213` noted.

### Round 11 - HG_PoseSide, heading attributes and Play proof status
**Roasted:** re-checked `HG_PoseSide` with nil, level, rotated and vertical cameras: nil reads
world forward (side = sin of stick angle), vertical uses the same screen-up `flatYaw` as turn,
and back reads 0. `flatYaw` remains present in `MovePoseRunner` (the two LSP findings stay
recorded open from batch 9). First real Play status: proof `1d98f4fa` / tested `97a3d8bf`
passed shot 01 camera/nameplate (card clear, full body visible), shot 02-vertical-camera, shot
08 strafe and shot 10-heading-lag. That closes the pass 9 problem 14 camera/nameplate proof
item as a Play PASS, but the frames are local only under `captures/movement-play-proof-r2/`
and not in this repo; fresh Play frames on current main are still owed.
**Fixed:** none (pass 5/6 side fix holds; Play status recorded).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 11 checks side across cameras,
`flatYaw` presence and the recorded Play identifiers; `baseline.py verify` OK.
**New problems:** proof frames are local only and not in the repo; fresh Play on current main
still owed.

### Round 12 - Backpedal 180, walkReverse and Play back separation record
**Roasted:** re-checked `S` on level 0/90, vertical down/up and nil cameras: heading `back`,
`backward` true, `turn_body` false, target = camera facing, side 0, steady backpedal 180
degrees by design, row 0.75 -> stride 3.06 walk / 3.765 sprint, heading ease 0.12 s.
`walkReverse` still negates `WalkAnim`/`RunAnim` speed; the locked baseline pass. The first
real Play pass recorded back separation `4.18` vs `1.53` (tested `97a3d8bf`), a gait/hip
failure in the other chat's lane; no gait value or file changed here.
**Fixed:** none (walkReverse and back row unchanged; Play number recorded).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 12 checks all cameras, stride values,
guard phrases and report `4.18` / `1.53` / `c33e6298`; `baseline.py verify` OK.
**New problems:** back separation Play read waits on the gait fix and fresh Play; `HG_PoseYaw`
±180 vs `HG_Facing` 0 stays a semantic record.

### Round 13 - Back diagonal 0.80 [est] row and Shift back-diagonal sprint gate
**Roasted:** backLeft/backRight stay 0.80 `[est], midpoint` in `plans/CLIP-SPEC-v2.md`,
stride 3.264 walk / 4.016 sprint, contact separation 1.632/2.008. First real Play recorded
back diagonal separation `3.41` vs `1.632` (gait overlap) and `Shift+S+A` / `Shift+S+D` did
not sprint. Source check: `PlayerMoves` keeps the no-backward-sprint gate `BACKWARD_DOT = -0.2`
and `sprintAllowed` requires `MoveDirection:Dot(flat camera forward) > -0.2`. `S+A` and `S+D`
dot the flat forward at `cos(135°) = -0.7071`, below `-0.2`, so the gate denies sprint; pure
`S` dots `-1` and is denied by design, `W` dots `1` and is allowed. The runbook shot 07 expects
`Shift+S+A` / `Shift+S+D` to sprint, which conflicts with that no-backward-sprint policy and
gate. Not changed here: this is a PlayerMoves/speed policy item, not a pose-runner value, and
needs the owner/stream decision; logged.
**Fixed:** none (row values unchanged; sprint-gate conflict recorded).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 13 checks the 0.80 rows, scaled
separation, CLIP-SPEC tag, `BACKWARD_DOT` dot values and report record; `baseline.py verify`
OK.
**New problems:** `Shift+S+A`/`Shift+S+D` sprint conflict: runbook shot 07 expects sprint,
`BACKWARD_DOT = -0.2` denies it; owner/stream decision needed. Back diagonal 0.80 remains
`[est], midpoint` and its Play read is blocked on the gait fix/fresh Play.

### Round 14 - First real Play gait failures recorded, overlap with Gait Play Proof Fix
**Roasted:** recorded the full first real Play failure list from proof `1d98f4fa` / tested
`97a3d8bf`: walk planted `0.057` vs `>=0.70`, separation `4.16` vs `2.04`, sole `2.48` vs
`1.03`; sprint planted `0.196`, separation `4.18` vs `2.51`, sole `3.06` vs `1.167`, slide
`0.069` vs `<=0.02`, start overshoot `29`; stride pop reads wrong (`1.29` studs jump vs
`0.255`, legs splay `~4.1`). The Gait Play Proof Fix chat `c33e6298-43e0-4b66-aace-c74a198c9213`
is fixing the gait swing and planted share now; this pass does not touch gait swing/planted
values or `MoveStride.luau` and records the overlap instead. Start overshoot `29` came from
`PlayerMoves` `BURST_SPEED = SPRINT_SPEED + 3` (26 -> 29) held for `BURST_HOLD = 0.20` s; it
is logged here and not changed (speed/burst is outside the pose-runner lane and an owner
decision is needed because the runbook asks 25.5 to 26.5 at every sample over 8 s). Locked
gait tables stay 4.08/5.02, reach 2.0, stance 0.5, lift 55; no gait number changed.
**Fixed:** none in gait; report/proof record only. Pose-runner fixes are rounds 03 to 07.
**Verified:** TEST ONLY. `test_movement_pass10.py` round 14 checks all Play numbers in this
report, unchanged gait tables, and the logged `SPRINT_SPEED + 3` / `BURST_HOLD = 0.20`;
`baseline.py verify` OK.
**New problems:** gait failures (planted, separation, sole, slide, stride pop, legs splay)
belong to overlap chat `c33e6298-43e0-4b66-aace-c74a198c9213`; start overshoot 29 needs an
owner decision on the sprint burst vs the 25.5-26.5 runbook band.

### Round 15 - Proof attributes published; Play look owed on current main
**Roasted:** checked `publish` writes `HG_PoseDirection`, `HG_PoseYaw`, `HG_PoseLean`,
`HG_PoseBank`, `HG_PoseWaist`, `HG_PoseArmOpen`, `HG_PoseStride`, `HG_PoseSpeed`,
`HG_PoseTrueSpeed`, `HG_PoseSprint`, `HG_PoseFov`, and `publishFeel` writes
`HG_PoseTurnBank`, `HG_StepLift`, `HG_PoseLift`, `HG_PoseSide`; tick writes `HG_Heading`,
`HG_HeadingAngle`, `HG_Facing`, `HG_ClipState`, `HG_ClipSpeed`. The first real Play pass
(proof `1d98f4fa` / tested `97a3d8bf`) passed shots 01, 02, 08 and 10, while shots 03-walk-gait,
04-sprint-gait, 05-rotated-camera, 06-back, 07-back-diagonal and 09-stride-pop failed on gait or
were before passes 6 to 9. A fresh Play pass on current main after these fixes is still
needed for the proof attributes and all gait/rotated/back rows.
**Fixed:** none (attributes already published; Play status recorded).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 15 checks all attribute writes and
the recorded Play shot names/status; `baseline.py verify` OK.
**New problems:** fresh Play on current main owed; proof attributes not yet re-read on the
fixed build.

### Round 16 - Runner pins, scope, attribute order and sprint lean
**Roasted:** runner stays 735 lines; pinned lines 193/194, 515-517 and 535/536 keep their
text; no joint C0/Transform write, no `Instance.new`, `LoadAnimation`, `WalkSpeed`,
`FieldOfView` or `Camera` in `MovePoseRunner.turn`; `MovePose` has no `Camera`; `MoveStride`
stays the only priority `Character + 12` hip writer and no other writer is >= 12. Sprint lean
stays `MovePose.LEAN = { walk = 3, sprint = 8 }`; the conflict 30-35 repo truth, 18-20 handoff
and about 15 Play is the owner call and is not changed. No pickaxe file, `RusticShapes.luau`,
`SAVE-LOCK.md`, `BOARD-BOOFY.md` or parked chibis/mine file was touched.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 16 and `baseline.py verify` OK.
**New problems:** sprint lean owner call still open (30-35 vs 18-20 vs about 15).

### Round 17 - Locked baseline verify and guarded tokens
**Roasted:** final baseline check on the edited tree: `python3 scripts/baseline.py verify`
prints `BASELINE OK`; all four pinned hashes match (`turn d37b8814caf6`, `walkReverse
c1915e379040`, `turnAlign.RigidityEnabled 17ab552d0fdd`, `walk clip id 5681e6583765`);
guarded `MovePose` lines remain [35,115,143,149,193,196] and no new guarded token was added
on the new lines (the yaw helper uses `EASE["turn"]`, not `EASE.turn`, and its name is
`easeHeadingYaw`, not `turnToward`). Walk 18 and sprint 26 stay locked; no locked number
changed.
**Fixed:** none (baseline verification).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 17 and `baseline.py verify` OK;
`docs/BASELINE-MOVEMENT.md` unchanged.
**New problems:** none.

### Round 18 - Stale prior source phrases updated; pass 9 and pass 8 checks still hold
**Roasted:** the pass 10 source edits changed three pinned source phrases: pass 9 checked the
old inline yaw expression (now calls `MovePose.easeHeadingYaw`) and the four old
unconditional turn row lines (now conditional zero-row skips); pass 8 checked
`MovePose.shortest(state.yaw, targetYaw)` inside the step body (now inside the helper). Updated
only those stale phrases in `scripts/test/test_movement_pass9.py` and
`scripts/test/test_movement_pass8.py`; both files keep 20 tests and full assertions, no check
loosened. `test_movement_pass9.py` and `test_movement_pass8.py` still pass 20/20.
**Fixed:** `scripts/test/test_movement_pass9.py` (two stale phrases), `scripts/test/test_movement_pass8.py`
(one stale phrase).
**Verified:** TEST ONLY. `test_movement_pass10.py` round 18 checks the updated phrases and 20
test methods in each prior file; focused run 20/20 each; `baseline.py verify` OK.
**New problems:** none.

### Round 19 - Docs, report, feed, queue, board heading and count mirror
**Roasted:** updated `docs/MOVE-POSE.md` with the pass 10 single yaw ease, `easeHeadingYaw`,
`deferRows`, zero-row turn skip and fresh Play note; added this `docs/MOVEMENT-AUDIT-PASS10.md`
(20 TEST ONLY rounds) and `scripts/test/test_movement_pass10.py` (20 tests). Updated the pass
10 feature and not-proven entries in `projects/hidden-gems/progress.json`, the queue DONE row
in `plans/QUEUE-REPO.md`, and posted the `BOARD-BUFFY.md` heading through
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 10: ..."`
(topic starts with `claim holds;`, claim in `plans/BOOFY-CLAIM.md` is open). The count mirror
in `README.md` is refreshed with `python3 scripts/maintain.py --write --ack-source --tests 2578`
after the full suite; `maintain.py --check --tests 2578` passes. Full suite result and counts:
2578 tests, 280 skipped, 4 failures on the rebased tree: 2 count-mirror lines (fixed by
`maintain.py --write`) and 2 known pre-existing failures (`test_every_push_posts`,
`test_standing_rules`). The earlier remote drift in `test_pickaxe_pass335` (the 03:28 FROM:
BUCK handoff heading also matched its pickaxe-335 regex) is fixed on main by `9465c9de`.
No off-limits file touched: `BOARD-BOOFY.md`,
`SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files and parked chibis/mine files are untouched;
sprint lean number unchanged.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS10.md`, `scripts/test/test_movement_pass10.py`;
updated `docs/MOVE-POSE.md`, `projects/hidden-gems/progress.json`, `plans/QUEUE-REPO.md`,
`BOARD-BUFFY.md` (via `post_heading.py`) and the count mirror via `maintain.py`.
**Verified:** TEST ONLY. `test_movement_pass10.py` 20 pass; `maintain.py --check --tests N`
passes; `post_heading.py` reports one heading added and 0 older headings lost; `baseline.py
verify` OK.
**New problems:** none beyond the carried open items; full suite has the known pre-existing
failures outside this pass.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
work, no save, no publish, no new Studio Play frame was captured from this cloud chat. Pass 10
fixed the pass 9 lane problems: yaw eases once with a valid `input.heading` row (round 03),
the heading ease string key has one `easeHeadingYaw` helper site (round 04), the runner defers
the five duplicate step row eases with `deferRows = true` (round 05), zero-row turn re-eases
skip `easePose` calls and equal values short-circuit (rounds 06/07), and direct callers keep
the documented world-axis fallback with one ease (round 08). Re-checked and recorded: camera
rows and attributes in all camera poses; backpedal 180 and `walkReverse`; back diagonal 0.80
`[est], midpoint`; lateral diagonal slide 0.7888; planted 0.70; contact separation 2.04/2.51
(scaled 1.938/2.3845, 1.53/1.8825, 1.632/2.008); swing sole 1.03 ±0.15 (margin 0.013);
sprint 26 for 8 s; stride pop 0.255/0.314/0.204; exact pole roll recorded; backpedal
`HG_PoseYaw` ±180 vs `HG_Facing` 0 recorded. First real Play results recorded: proof
`1d98f4fa` / tested `97a3d8bf` passed shots 01 camera/nameplate, 02 vertical camera, 08
strafe and 10 heading lag; gait failures (walk planted 0.057, separation 4.16, sole 2.48;
sprint planted 0.196, separation 4.18, sole 3.06, slide 0.069, start overshoot 29; stride pop
1.29 vs 0.255; legs splay ~4.1) belong to the Gait Play Proof Fix chat `c33e6298-43e0-4b66-aace-c74a198c9213`
and are not changed here. `Shift+S+A` / `Shift+S+D` did not sprint because `BACKWARD_DOT = -0.2`
denies `-0.7071`; runbook shot 07 conflicts, logged for owner/stream. Locked baseline walk 18,
sprint 26, turn, walkReverse, rigidity, walk clip id is unchanged (`BASELINE OK`). Sprint lean
stays the owner call (30-35 repo truth, 18-20 handoff, about 15 Play) and is not changed.
Full suite at close-out: 2578 tests, 280 skipped, 4 failures on the rebased tree - 2
count-mirror lines before `maintain.py --write` (now fixed) and 2 known pre-existing failures
(`test_every_push_posts`, `test_standing_rules`). The earlier remote drift in
`test_pickaxe_pass335` is fixed on main by `9465c9de`. All 20 pass 10 tests, 20 pass 9 tests
and 20 pass 8 tests pass; count mirror is 2578.
**Fixed:** rounds 03 to 07 pose-runner source fixes, rounds 04/05/19 docs/tests/feed/queue/board
sync; no gait swing/planted value changed, no locked baseline line moved.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass10.py` 20 pass; pass 9 and pass 8
20 pass each; `maintain.py --check --tests 2578` passes after the full suite; `post_heading.py`
added one heading with 0 older headings lost; prior pass 1 to 9 reports intact; no Studio Play
claim is made here.
**New problems:** (1) gait root cause overlap: planted share, separation, sole, slide, stride
pop and legs splay are owned by chat `c33e6298-43e0-4b66-aace-c74a198c9213`, not changed here;
(2) start overshoot 29 from `PlayerMoves` `BURST_SPEED = SPRINT_SPEED + 3` / `BURST_HOLD = 0.20`
conflicts with the runbook 25.5-26.5 band, owner decision needed; (3) `Shift+S+A` / `Shift+S+D`
sprint denied by `BACKWARD_DOT = -0.2` while runbook shot 07 expects sprint, owner/stream
decision needed; (4) fresh Play on current main after pass 10 is owed for proof attributes,
rotated camera, back, back diagonal and gait rows, since first Play tested `97a3d8bf` before
passes 6 to 9; (5) proof frames from first Play are local only and not in the repo; (6) sprint
lean conflict 30-35 vs 18-20 vs about 15 stays owner call; (7) back diagonal 0.80 `[est],
midpoint` needs one real Play stride read; (8) lateral diagonal slide 0.7888 cannot be locked
by the X-only hip writer; (9) exact-pole camera roll stays inherent yaw/roll coupling;
(10) backpedal `HG_PoseYaw` ±180 vs `HG_Facing` 0 stays a semantic record; (11) direct callers
without `input.heading` keep the world-axis fallback by design; (12) the heading ease string
key still couples the `EASE["turn"]` field name at one `easeHeadingYaw` site; (13) CPU cost of
the ease path was not measured (no Luau runtime here), only call count reduced and equal-value
early return added; (14) `MovePoseRunner.flatYaw` LSP findings stay recorded open from batch 9;
(15) carried open records: planted 0.70, separation 2.04/2.51, sole 1.03 ±0.15, sprint 26 for
8 s, stride pop 0.255/0.314, back diagonal 0.80, lateral 0.7888.
