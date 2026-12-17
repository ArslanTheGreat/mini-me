# Movement audit pass 2 - 20 rounds on the R6 rig (repo side)

Owner: movement stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict, not resolved here.

## What pass 2 audited

Pass 1 (`docs/MOVEMENT-AUDIT-PASS1.md`, `ff18a18d`) closed 20 TEST ONLY repo fixes. The real
Studio Play proof (`321abb99`, `captures/movement-r6/`) then measured planted share 0.205 walk /
0.194 sprint (target 0.70), stride separation 3.36 / 3.31 studs (clip target 4.08 walk / 5.02
sprint), and a wrong round 17 reversal rule (0 degrees off travel against the locked v635
backpedal). The Feet Planting And Stride Fix chat landed `1418adeb` with `MovePose.STRIDE` walk
4.08 / sprint 5.02, `GAIT` helpers, `MoveStride.luau` writing the two R6 hip `Motor6D` joints,
`Locomotion` starting it and `docs/BACK-REVERSAL-NOTE.md`.

At the start of pass 2, `1418adeb` was only on `origin/freebuff/0778d28ea0c6c2ad733febdc`, not
on `origin/main` (`735e4c32`). Round 01 imports it into the audit tree (`f8715d80`) and keeps
main's later commits, then rounds 02 to 20 audit the fix against the handoff clips 8865 to 8868
and the repo truth (`plans/RUN-CYCLE.md`, `plans/MOVEMENT-CLOSE-READ.md`,
`docs/MOVEMENT-PLAY-PROOF.md`).

## Closed numbers used in pass 2

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.SPRINT_SPEED` |
| clip stride per cycle | walk **4.08** (strip 3.96), sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| clip step length / feet split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md` section 2 |
| stock R6 leg length | **2.0** studs | `StarterCharacter.rbxmx` Left/Right Leg size Y 2 |
| swing knee lift / sole rise | **55** degrees, **1.17** stud max, **1.03 ±0.15** clip | `MovePose.GAIT.lift`, `plans/RUN-CYCLE.md` |
| planted share target | **0.70** or better; planted foot slides **2%** or less | `docs/MOVEMENT-PLAY-PROOF.md`, `docs/PROOF-CONTRACT.md` |
| cadence at our speeds | walk **4.41** cycles/s (0.227 s), sprint **5.18** cycles/s (0.193 s) | `plans/RUN-CYCLE.md` section 7 |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md`, `docs/BASELINE-MOVEMENT.md` |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** (poseLean max 8.0 / torso 15.0) | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |

## Round log

### Round 01 - Fix commit reachability and locked baseline
**Roasted:** `1418adeb` was not on `origin/main` (`735e4c32`): main had no `MoveStride.luau`, no
`MovePose.STRIDE` / `GAIT`, no `docs/BACK-REVERSAL-NOTE.md` and no `test_move_stride.py`, so the
fix claimed by the handoff could not run on main. Main was 3 commits ahead with the pickaxe clip
8860 fix (`db177a50`, `5aa18920`, `735e4c32`), and README, `BOARD-BUFFY.md` and `progress.json`
conflicted on the test count.
**Fixed:** cherry-picked `1418adeb` onto the audit tree as `f8715d80`; kept main's newer pickaxe
8860 commits and both board heading sets; resolved the mirror conflicts without losing an older
heading. No baseline item changed.
**Verified:** TEST ONLY. `MovementStride` files present; `scripts/test/test_move_stride.py` 10
tests pass; `test_move_pose.py` 31 pass; `python3 scripts/baseline.py verify` prints `BASELINE
OK - the four guarded items match docs/BASELINE-MOVEMENT.md`.
**New problems:** the imported gait numbers need checking against the R6 leg and the clip strip
(rounds 02 to 05).

### Round 02 - Clip stride per cycle vs contact foot separation
**Roasted:** `MovePose.STRIDE` 4.08 / 5.02 is the clip stride **per cycle** (`plans/RUN-CYCLE.md`
section 2: walk 3.96 per cycle, run 5.02 per cycle; step length 1.98 / 2.51). The fix used the
per-cycle value as the front-to-back foot separation (`footAt` front at `+stride/2`, rear at
`-stride/2`) and set `cycleDistance = 2 * stride`, giving 8.16 walk / 10.04 sprint studs per
cycle. That is the 10.4-stud stride RUN-CYCLE section 7 says no 2-stud leg can make, and the
cadence came out half the ground-lock rate. The proof's "4.08 / 5.02 studs (split ±2.04 / ±2.51)"
target double-counts the per-cycle stride; RUN-CYCLE's own feet split at contact is the step
(+1.98 walk / +2.51 run).
**Fixed:** `MovePose.cycleDistance` now returns one clip stride per cycle; `footAt` sweeps one
step (half the stride) from `+stride/4` ahead to `-stride/4` behind in stance and returns to
`+stride/4` in swing; `separationFor` returns the step length 2.04 walk / 2.51 sprint; cadence is
`speed / stride` = 4.41 cycles/s walk (0.227 s) and 5.18 cycles/s sprint (0.193 s), matching
RUN-CYCLE section 7 clip playback 2.16x / 2.07x. Updated `docs/MOVE-POSE.md` and
`test_move_stride.py`.
**Verified:** TEST ONLY. `test_move_stride.py` 10 pass: stride per cycle 4.08 / 5.02, contact
separation 2.04 / 2.51, cadence 0.227 s walk / 0.193 s sprint; baseline verify OK.
**New problems:** `GAIT.reach` is still the non-R6 2.6 value (round 03).

### Round 03 - R6 leg reach and the drawn foot
**Roasted:** `MovePose.GAIT.reach` was 2.6 while the stock R6 leg is one rigid 1 x 2 x 1 part with
the hip joint at its top (`StarterCharacter.rbxmx` Left/Right Leg size Y 2; Left Hip C0 y -1,
C1 y 1), so the hip-to-sole length is 2.0 studs. `hipFor(offset)` returned `asin(offset / 2.6)`,
and the drawn foot is `2 * sin(angle) = 0.769 * offset`: during stance the model swept the foot
back one step but the drawn foot only moved back 77% of that, so it still slid forward at 23.1% of
the body speed. That fails the planted-foot 2% or less target even though the abstract helper
looked exact.
**Fixed:** `GAIT.reach` is 2.0 (the R6 leg length read from `StarterCharacter.rbxmx`). `hipFor`
now maps offset to `asin(offset / 2.0)`, so the drawn foot moves exactly with the model offset
under the 2-stud leg; the walk/sprint offsets (±1.02 / ±1.255) sit well inside reach and give
hip angles 30.7 / 38.9 degrees, close to the clip thigh ±42 / -38.
**Verified:** TEST ONLY. `test_move_stride.py` parses the R6 leg length and checks
`GAIT.reach == 2.0` and `offset == leg * sin(hip angle)`; 10 tests pass; baseline verify OK.
**New problems:** the planted-share test counted every stance frame as planted (round 04).

### Round 04 - Planted share test harness honesty
**Roasted:** `test_the_stance_foot_holds_still_on_the_ground` did `planted += 1` under the same
`if lift == 0.0` as `stance_frames += 1`, so the share was always 1.00 and the `>= 0.70` target
could never fail. The drift check compared abstract `footAt` offsets, not the drawn R6 foot, so
the 2.6 reach slide was invisible.
**Fixed:** the test now simulates both feet over 4 s at 60 fps, draws each foot with the 2-stud
R6 leg (`leg * sin(hipFor(offset))`), counts only stance frames whose drawn world position moves
2% or less of a body step, and asserts planted share >= 0.70 and drift <= 0.02 at walk 18 and
sprint 26, forward and backpedal. A negative control with the old reach 2.6 must drop under 0.70
and drift over 0.02; that control proves the check can fail.
**Verified:** TEST ONLY. Correct reach: share 1.000, worst drift 0.000 at walk and sprint, both
directions. Reach 2.6 control: share 0.150 / 0.175, worst drift 0.231, so it fails the target.
**New problems:** swing knee lift is still only 12 degrees (round 05).

### Round 05 - Knee lift and swing sole
**Roasted:** `GAIT.lift` was 12 degrees. The clip target is 50-60 degrees knee lift and a swing
sole of 1.03 ±0.15 studs (`plans/RUN-CYCLE.md`, `plans/MOVEMENT-CLOSE-READ.md`); 12 degrees gives
only 0.044 studs at mid-swing. R6 has one rigid leg part, not a knee joint, so the hip pitch is
the only lever; the stock clip's fold cannot supply it once `MoveStride` owns the hips.
**Fixed:** `GAIT.lift` is 55 degrees (inside the 50-60 degree clip band); the max swing angle is
65.4 degrees, still below the torso, and the max sole rise is 1.167 studs, inside the clip
1.03 ±0.15 band.
**Verified:** TEST ONLY. `test_move_stride.py` checks 50 <= lift <= 60, max swing angle < 90,
0.88 <= max sole <= 1.18; 10 tests pass; baseline verify OK.
**New problems:** the writer can capture a stance-bent base C0 (round 06).

### Round 06 - MoveStride stance handoff and base C0 capture
**Roasted:** `MoveStride.frame` captured `baseC0` before checking `stanceAllows(character)`. If a
character changed while crouched or prone, or the first frame ran during a stance, `baseC0` was
the `StancePoseRunner` bent hip C0; after standing, `MoveStride` would restore that bent base and
add the gait on top. `restore(state, false)` on a stance also dropped `wrote` while the old C0
stayed until the stance writer replaced it.
**Fixed:** the state is only captured when `stanceAllows(character)` is true (stand, not climb);
during stance `MoveStride` leaves the state nil and never reads the bent hips as base. When the
stance ends, `StancePoseRunner` restores its base at `Character + 11` and `MoveStride` captures
that restored base at `Character + 12`.
**Verified:** TEST ONLY. `test_move_stride.py` checks the `stanceAllows` guard appears before
`capture(character)`; 10 tests pass; `StancePoseRunner` source still restores both hips at +11;
baseline verify OK.
**New problems:** direction stride scaling is not applied (round 07).

### Round 07 - Direction stride scale in MoveStride
**Roasted:** `MovePose.ANGLES` gives each direction a stride kept value (forward 1.00, forward
diagonal 0.95, left/right 0.85, back diagonal 0.80, back 0.75) and `MovePoseRunner` publishes it
as `HG_PoseStride`, but nothing reads that attribute. `MoveStride` skips pure strafes and uses
the full forward stride for backpedal and forward diagonals, so the back row's 0.75 is never
applied to the legs. The stock R6 clips likewise do not read the value.
**Fixed:** none in this pass; applying direction scaling to `MoveStride` needs a Play-visible
change to back and diagonal leg length and is outside the planted-foot fix. Recorded as an open
new problem.
**Verified:** TEST ONLY. Source read of `MovePoseRunner` and `MoveStride` shows `HG_PoseStride`
is set only; `test_move_pose.py` still passes and the direction rows are unchanged.
**New problems:** open — direction stride kept values need wiring or a doc decision (owner /
Play read).

### Round 08 - Backpedal gait phase and world lock
**Roasted:** under the locked v635 baseline `S` keeps the camera facing and plays `WalkAnim`
reversed. `MoveStride` passes the signed forward distance to `gaitPhase`; for `S` the signed
distance is negative, so the phase runs backward while the body moves backward. Checked the sign
and the Lua `% 1` result: the phase stays in `[0, 1)`, the stance offset increases by the body
step while the body moves back, so the drawn foot stays on the same world point. No spin, no
backward sprint, back speed remains 18. The only gap is the unapplied back stride scale (round
07).
**Fixed:** none needed in code; the backpedal world-lock is covered by the negative-distance
case of the planted-share test.
**Verified:** TEST ONLY. The negative signed simulate gives planted share 1.000 and drift 0.000
at walk 18 and sprint 26; `docs/BACK-REVERSAL-NOTE.md` records the 180 degree design; baseline
verify OK.
**New problems:** none new beyond round 07's open direction scale.

### Round 09 - Lean at rest, growth with speed and return to zero
**Roasted:** pass 1 round 02 fixed permanent rest lean and eased release; the Play proof round 18
measured rest `poseLean 0.0`, walk mean 3.08 / max 3.4 with torso 4.73 / 5.0, sprint mean 7.68 /
max 8.0 with torso 14.38 / 15.0, and release back to 0.0 by +0.968 s. `MoveStride` writes only
hips and does not touch lean, speed, `HG_PoseLean` or `HG_PoseSpeed`.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_move_pose.py` (lean 3 walk / 8 sprint, rest 0, ease), pass 1
rounds 02 and 13 tests, and `test_move_pose_runner.py` pass; the Play proof values are recorded
in `captures/movement-r6/proof.md` and `docs/MOVE-POSE.md`.
**New problems:** the sprint lean target is still the unresolved conflict (round 10).

### Round 10 - Sprint lean conflict, recorded and not resolved
**Roasted:** three numbers disagree by about 14 degrees: repo Play truth 30-35 degrees with
31.6 mean / 32 peak (`plans/MOVEMENT-CLOSE-READ.md`, `docs/R6-ACCEPTANCE.md`), handoff second
close read 18-20 degrees with run 8-12 (`buffy-notes.md` section 4), and the new real Play proof
measured poseLean max 8.0 / torso lean max 15.0 (`captures/movement-r6/proof.md`). The rig's
current table is `MovePose.LEAN = { walk = 3, sprint = 8 }` with a 9 degree start beat, a 25.5
studs/s sprint gear and a 0.45 s ease. `docs/SPRINT-LEAN-CONFLICT.md` recommends 18-20 but no
owner ruling exists.
**Fixed:** none — the number is not changed and the conflict is not resolved. Recorded both reads
and the measured 15 degree read in this report; the owner decides.
**Verified:** TEST ONLY. `test_movement_pass2.py` pins `MovePose.LEAN` 3 / 8, sprint gear 25.5
and ease 0.45, and the conflict doc still carries both reads.
**New problems:** owner call on 18-20 vs 30-35 vs the current 8 (+9 beat).

### Round 11 - Round 17 reversal check rule and locked baseline
**Roasted:** pass 1's runbook asked for `reversal angle 0 degrees off travel`, written for the
clip's turn-to-face-travel design. That contradicts the locked v635 baseline, where `S` keeps the
camera facing and reverses `WalkAnim`; steady backpedal is 180 degrees by design. The real Play
proof measured facing-vs-velocity 0 forward, then 180 from +0.134 s, with heading easing 52.5 /
112.0 / 144.7 / 161.3 / 174.7 / 180.0 and no sustained 46 degree residual. Only the check rule
was wrong, not the movement code.
**Fixed:** `docs/BACK-REVERSAL-NOTE.md` records the clip read, the locked baseline and the
verdict; `docs/MOVEMENT-PLAY-PROOF.md` section 1 and round 17/19/20 rows now say no sustained 46
degrees off travel, steady backpedal 180 by design. No reversal code changed and the four
baseline hashes are unchanged.
**Verified:** TEST ONLY. `test_movement_pass2.py` checks the corrected note and runbook rule and
runs `baseline.faults` -> []; `baseline.py verify` OK. `docs/MOVEMENT-AUDIT-PASS1.md` is kept as
history (not overwritten).
**New problems:** `docs/MOVEMENT-AUDIT-PASS1.md` line 92 still quotes the old 0 degree rule as
pass 1's then-open Play debt; it is superseded by this round and left as history.

### Round 12 - MoveStride joint scope and writer order
**Roasted:** the new writer must not add a second leg owner or run before another joint writer.
`MoveStride` looks up `Left Hip` and `Right Hip` `Motor6D` only, pins `Transform` to identity,
creates no instance and loads no animation; its priority is `Character + 12`. Other writers are
`MoveFeel` `HG_RunArms` at `Character + 1`, `PickaxeSwing` at `Character + 10` and
`StancePoseRunner` at `Character + 11`; no writer runs at or after +12. `Locomotion` requires
`MoveStride` on join and the Rojo `src/client` folder publishes it. `MovePoseRunner` still writes
no joint (`test_move_pose_runner.py`).
**Fixed:** none needed; added a pass 2 guard test that scans every `RenderPriority.Character.Value
+ N` in the beta source and fails on any writer at or after MoveStride.
**Verified:** TEST ONLY. `test_move_stride.py` writer tests and `test_movement_pass2.py` writer
order test pass; baseline verify OK.
**New problems:** none.

### Round 13 - R6-only rig guard and no R15 or fake parts
**Roasted:** the writer could run on a non-R6 body if the guard were missing. `MoveStride.capture`
requires `Enum.HumanoidRigType.R6`, `HumanoidRootPart` and `Torso`, and finds both hip `Motor6D`
joints; it warns once and returns nil otherwise. No `Left Leg`/`Right Leg` writes, no fake hair,
collar or welded block; `StarterCharacter.rbxmx` is 7 stock R6 parts and 6 stock joints.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_move_stride.py` asserts the R6 guard and no leg/shoulder/root
writes; `test_r6_only_rig.py`, `test_blocky_body.py` and `test_r6_audit_round*.py` focused tests
pass; baseline verify OK.
**New problems:** none.

### Round 14 - MOVE-POSE documentation consistency
**Roasted:** the fix added the ground-locked stride section to `docs/MOVE-POSE.md` but left the
older "How the studio chat calls it" and "No joint writes on the player rig" text saying
`MovePoseRunner` is the one caller and the stock clips own every limb joint. That contradicts
`MoveStride` writing the two hips. The new section also still showed reach 2.6, lift 12,
`cycleDistance = 2 * stride` and separation 4.08 / 5.02 after rounds 02 to 05 corrected them.
**Fixed:** updated `docs/MOVE-POSE.md` to name `MoveStride` as the one hip writer (hips only,
rest of limbs stock R6), reach 2.0, lift 55, one cycle = one stride, separation 2.04 / 2.51,
cadence 0.227 s walk / 0.193 s sprint, and the open direction stride note.
**Verified:** TEST ONLY. `test_move_pose.py` 31 tests pass; `test_movement_pass2.py`
doc consistency test passes; baseline verify OK.
**New problems:** none.

### Round 15 - Proof camera, nameplate and photo mode
**Roasted:** pass 1 rounds 07, 08, 09 and 17 fixed proof camera collision rays, late `PlayerGui`
binding while photo mode is on, exact part-name lookup before substring, and floor-miss fallback
to target height. `MoveStride` touches no camera and no GUI. The real Play proof frames still
carry HUD overlap and a rear-right 3/4 view in some rounds, and the JPG frames are local only;
that is Play-side proof debt, not a repo regression.
**Fixed:** none needed in code.
**Verified:** TEST ONLY. `test_movement_pass1_round07/08/09/17.py` focused tests pass; baseline
verify OK.
**New problems:** fixed-camera, nameplate-clear Play frames are still owed from the laptop re-capture.

### Round 16 - Sprint FOV 70 to 78 and character reset
**Roasted:** pass 1 round 16 reset the sprint FOV on a new local character. `MovePose.FOV` is
base 70, sprint 78, 0.4 s, sprint gear only; `MoveStride` writes no camera and no FOV. No
regression from the gait writer.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_movement_pass1_round16.py`, `test_move_pose.py` FOV/lean checks and
`test_move_pose_runner.py` pass; baseline verify OK.
**New problems:** none.

### Round 17 - Sprint arm overlay, no backward sprint and flat camera dot
**Roasted:** pass 1 rounds 18 and 19 stopped the `MoveFeel` sprint arm overlay on death/body swap
and checked the no-backward-sprint dot against the flat camera forward. Those paths do not touch
hips and `MoveStride` leaves shoulders alone. The locked `walkReverse` / `turn` / rigidity text
is unchanged.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_movement_pass1_round18/19.py`, `test_move_pose_runner.py`,
`test_backward_walk.py` and `baseline.py verify` pass.
**New problems:** none.

### Round 18 - FootIK, FootDust and landing hooks
**Roasted:** pass 1 round 15 made `FootIK` ground rays respect collision and round 20 stopped
old footstep sound on body change. `FootIK` is R6-only and still unwired; it does not fight
`MoveStride` for the hips. `FootDust` is read-only place-owned and only listens to movement.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_movement_pass1_round15/20.py`, `test_foot_ik.py` and
`test_r6_audit_round2.py` focused tests pass; baseline verify OK.
**New problems:** `FootIK` remains unwired by design; no change.

### Round 19 - Locked speeds, speed hold and cadence at 18 and 26
**Roasted:** locked walk 18 and sprint 26 are unchanged in `MovePose.WALK_SPEED` /
`SPRINT_SPEED` and `PlayerMoves`; `MoveStride` does not write `WalkSpeed`. One cycle is one clip
stride at the real speed: walk 18 / 4.08 = 4.41 cycles/s (0.227 s), sprint 26 / 5.02 = 5.18
cycles/s (0.193 s, the RUN-CYCLE section 7 0.193 s cycle). The open speed-hold fault in
`plans/MOVEMENT-CLOSE-READ.md` (reads 28.5 down to 6.1 with WalkSpeed held at 26) is a real Play
behaviour and is not fixed by a repo constant; it still needs the laptop Play proof.
**Fixed:** none needed; the gait cadence now matches the documented ground-lock rate.
**Verified:** TEST ONLY. `test_move_stride.py` cadence and stride tests, `test_move_pose.py`
walk 18 / sprint 26 check, `test_movement_pass2.py` baseline check and `baseline.py verify` pass.
**New problems:** speed hold at 26 for 8 s still needs one real Play read.

### Round 20 - Close-out, suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY. The fix
import `f8715d80` plus this pass 2 tree changes only movement code, docs and tests; the round 7
lock, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked mine/chibis, Boofy files and Studio state are
untouched. Locked baseline numbers stay as they are: walk 18, sprint 26, turn, walkReverse,
rigidity, walk clip id. Sprint lean stays the recorded conflict (repo 30-35, handoff 18-20, Play
measured about 15 / poseLean 8) with no number changed.
**Fixed:** pass 2 fixes in rounds 02 to 06 and 14 (gait scaling, R6 reach 2.0, planted-share test
honesty, lift 55, stance base capture, MOVE-POSE doc); new guards in
`scripts/test/test_movement_pass2.py`.
**Verified:** TEST ONLY. The branch was rebased onto the newer `origin/main` before push
(origin/main had moved to `1a6bfa8e` with the pickaxe audit pass 2 and gemkin docs updates): the
fix heading and the pass 2 heading were merged into `BOARD-BUFFY.md` without losing any newer
heading, and no new main file was reverted. After the rebase the first full suite discovery ran
`1996 tests in 77.219s` with `FAILED (failures=3, skipped=17)`: 2 were the count mirror (README.md
and the progress feed said 1980; the suite holds 1996 after the 2 new main tests) and 1 was
`test_the_boards_are_not_silent` (`BOARD-BOOFY.md` newest heading 2026-12-16 22:22 older than 30
minutes while TASKS.md has 16 queued rows). `python3 scripts/maintain.py --write --ack-source
--tests 1996` mirrored 1996 into README.md and the progress feed and acknowledged the source and
content digest; the pass 2 FROM: BUCK heading (2026-12-17 00:22) refreshes `BOARD-BUFFY.md`.
`test_all_luau_parse` checked 142 src files with luau-analyze and 0 syntax errors;
`test_move_stride.py` 10 pass and `test_movement_pass2.py` 6 pass; `baseline.py verify` OK. Final
full suite after the sync ran `Ran 1996 tests in 76.244s`, `FAILED (failures=1, skipped=17)`. The
one expected non-clean test is `test_the_boards_are_not_silent` for `BOARD-BOOFY.md` only:
`BOARD-BOOFY.md` is off-limits for this pass and was not touched. `python3 scripts/maintain.py
--check --tests 1996` reports consistent feed, docs and links. `docs/MOVEMENT-AUDIT-PASS1.md` is
left untouched. No real Studio Play frame was captured from this cloud chat.
**New problems:** open debt carried forward: (1) owner ruling on sprint lean 30-35 vs 18-20;
(2) one laptop Play re-measure of planted share (target 0.70), contact separation, swing sole and
sprint speed hold 26 for 8 s on the corrected gait; (3) `MoveStride` direction stride kept rows
are not applied (round 07); (4) the Play proof frames are local only and the runbook camera /
nameplate frames are still owed; (5) pass 1's historical line 92 still quotes the old 0 degree
reversal rule as pass 1 debt.

### Pass 2 follow-up - Direction stride kept rows wired (2026-12-17)

**Roasted:** round 07 left `MovePose.ANGLES` direction stride kept rows published only as
`HG_PoseStride`; `MoveStride` used the forward stride for backpedal and forward diagonals. The
records do give clear kept rows in `docs/MOVE-POSE.md`: forward 1.00, forward diagonals 0.95,
back diagonals 0.80, back 0.75 (back diagonals are tagged `[est], midpoint` in
`plans/CLIP-SPEC-v2.md`; pure strafes 0.85 keep the stock clip in `MoveStride`).

**Fixed:** `MovePose` now has `DIRECTION_STRIDE_FALLBACK = "forward"` and `strideScaleFor`;
`strideFor`, `cycleDistance`, `cadenceFor`, `gaitPhase`, `footAt` and `separationFor` take an
optional direction and scale the stride by that kept row, so the planted-foot lock and cadence
follow the scaled stride. `MoveStride` reads `HG_PoseDirection`, falls back to the named forward
row when absent or unknown, publishes `HG_StrideDirection` and `HG_StrideScale`, and passes the
direction to every gait helper. Pure strafes still restore the stock clip. Backpedal 180 stays by
design; forward gait 4.08 / 5.02, reach 2.0, lift 55, planted share target 0.70 and the locked
baseline are unchanged.

**Verified:** TEST ONLY. `test_move_stride.py` checks the kept rows scale back 0.75, back
diagonals 0.80 and forward diagonals 0.95, separation and cadence follow the scaled stride, the
planted-share simulation holds >= 0.70 with drift <= 0.02 for back and diagonals, the fallback
keeps unknown directions on forward, and the writer source reads `HG_PoseDirection` and calls
the direction-aware helpers; `test_movement_pass2.py` checks the doc and this note; baseline
verify OK. No Studio Play pass was run here.

**New problems:** open note: the back diagonal kept rows 0.80 are `[est], midpoint` in
`plans/CLIP-SPEC-v2.md`, so one real Play read of back stride is still owed; pure strafes
(`left` / `right`, 0.85) are still not driven by `MoveStride` and keep the stock clip.
`docs/MOVE-POSE.md` now records the wiring in place of the old open pass 2 note.
