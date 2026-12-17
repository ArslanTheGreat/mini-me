# MOVEMENT-PLAY-FIX-R3-PASS2 - second Studio Play pass gait fix (TEST ONLY)

Repo side only: **TEST ONLY**. No Studio Play was run in this chat, no save, no publish, no
`SAVE-LOCK.md` edit, no map or pickaxe source edit. Play is owned by the laptop chat; this
report records the code and tests for the third gait round (R3) against the second Play pass.

## Input proof

- Second Play pass: proof commit `bd8442aa` (handoff), tested commit `8231eeb9`. The proof
  files are local only on TahaLaptop (`captures/movement-play-proof-r2-pass2/proof.md` and
  `proof.json`) and `bd8442aa` is not on origin/main; the numbers below are the handoff
  second-pass readings. First-pass proof `1d98f4fa` on `97a3d8bf` is committed in
  `captures/movement-play-proof-r2/`.
- Already passing in the second pass and kept: walk planted 0.703, contact 1.997, sole 0.994;
  sprint 26 held 8 s with no 29 overshoot, planted 0.915; shots 01, 02, 08, 10; one hit at
  frame 7, duplicate clicks ignored, respawn and re-equip.
- Failed in the second pass and targeted here:
  - planted slide walk 0.0413, sprint 0.0592, back 0.0636 (target <= 0.02)
  - cadence walk 4.23 (4.3-4.5), sprint 5.47 (5.0-5.3), back 5.60 (5.7-6.1), back diagonal
    walk 5.95 (5.3-5.7)
  - sprint start ease 0.13-0.17 s (target 0.45 s)
  - sprint contact 2.331 (2.35-2.67), sprint sole 0.848 (0.88-1.18)
  - shot 05 rotated W+A 1.704 (1.788-2.088), S+A 1.804 (1.482-1.782)
  - shot 09 raw one-frame foot jump 1.018 / 1.076 (S) and 0.618 / 0.558 (SA), target
    0.255 / 0.204; the pose holds.
  - shot 11 proof stills overexposed white, pick head and seam not readable.

## Root causes

1. **Speed jitter reached the nonlinear stride.** `MoveStride` computed `speed = magnitude /
   step` every frame and passed it to `MovePose.strideFor`, which is smooth between 18 and 26.
   Root speed jitter changed the stride every frame, so the stance sweep no longer matched the
   ground distance (slide 0.0413-0.0636) and the cadence biased low below 18 (walk 4.23,
   back 5.60, back diagonal 5.95) and high above 26 (sprint 5.47). The sprint contact 2.331
   was the same stride moving under the same jitter.
2. **The stock clip's torso orient moved the hip anchors and the leg plane.** The Animator
   writes `RootJoint.Transform` with the clip's 5 degree walk / 15 degree sprint pitch (plus
   roll and bob). The hip `C0` write lived in the torso frame, so the torso pitch rotated the
   leg direction and moved the hip anchors: sprint swing sole measured 0.848 below 0.88 and
   the rotated shot 05 contacts read 1.704 / 1.804 against 1.788-2.088 / 1.482-1.782.
3. **A brief quiet/gate frame restored the stock pose.** During the W->S reversal a frame
   with speed under `QUIET_SPEED` or along-share under `ALONG_SHARE` restored the base hip
   `C0`, taking the gait pose away for one frame and then putting it back. That is the shot 09
   raw one-frame foot jump 1.018 / 1.076 (S) and 0.618 / 0.558 (SA) against the recorded
   0.255 / 0.204 row change.
4. **Sprint pose speed rose with the walk ease.** `MovePose.step` eased `state.speed` with
   `EASE.speed = 0.14` even into a sprint. The Play probe timed the pose speed start at
   0.13-0.17 s instead of the 0.45 s sprint ease (`EASE.sprint`).

## Fix (movement code only)

- `Shared/MovePose.luau` (baseline locked movement file; the fix truly belongs here because
  the stride and speed ease numbers live in this module):
  - added `MovePose.STRIDE_GEAR = 22` and `MovePose.gearSpeed(speed)`: speeds at or above 22
    return sprint 26, below return walk 18. The split sits far from both steady speeds so
    root jitter cannot cross it.
  - `MovePose.step` now chooses `local speedEase = if (sprint or sprintInput) and speed >
    (state.speed or 0) then MovePose.EASE.sprint else MovePose.EASE.speed`, so a sprint start
    (Shift held or sprint gear rising) uses 0.45 s while walk start and slowing keep 0.14 s.
    `EASE.sprint = 0.45`, `SPRINT_GEAR = 25.5`, walk 18, sprint 26, `LEAN` 3/8, `FOV`, `BEAT`
    and the guarded turn/walkReverse/rigidity/walk-clip baseline are unchanged.
- `client/MoveStride.luau`:
  - keeps the raw ground speed as `groundSpeed` for `HG_StrideSpeed`, then locks the gait
    speed with `MovePose.gearSpeed(groundSpeed)` before `strideFor`, `gaitPhase`, `footAt`,
    `separationFor` and `cycleDistance`. The phase still advances by the full ground
    distance and the published cadence stays `(magnitude / step) /
    MovePose.cycleDistance(speed, direction)`.
  - reads the stock `RootJoint` `C0/C1/Transform` only (never writes RootJoint): in
    `PreSimulation` `pinHips` computes `torsoRel = C0 * Transform * C1^-1`, puts each hip
    anchor back at its rest root position with `PointToObjectSpace(restAnchor)`, converts the
    root-frame leg direction into the torso frame with `VectorToObjectSpace(dirRoot)`, and
    writes only `Left Hip` and `Right Hip` `C0` plus `Transform = CFrame.identity`. The torso
    clip lean stays visible on the torso; it no longer tilts the legs or moves the hip line.
    `Right Shoulder.Transform` is never used, there is no R15 and no other joint write.
  - holds the last pose and hip pin across a brief quiet/gate frame while the stick is still
    held: `MoveStride.GRACE_SECONDS = 0.12`, `state.graceLeft` decrements inside the gate
    branch and returns before `restore`; a true stop (`MoveDirection` not held) restores
    immediately as before, and `restore` clears `graceLeft = 0`. This removes the one-frame
    stock-pose pop in shot 09 while keeping the pose held.
- No changed file is one of Boofy's 13 read-only files. `MovePoseRunner`, `PlayerMoves`,
  `Locomotion`, `LocomotionSet`, `FootDust`, `SprintWind`, `MoveR6Layer` and the map/pickaxe
  source were not edited. `docs/BASELINE-MOVEMENT.md` and `scripts/baseline.py verify` are
  OK. Every open owner call stays untouched: sprint lean number, backward sprint
  `BACKWARD_DOT` for Shift+S+A/S+D, tier gate authority, 320 px HUD overlap, canonical
  pippa/anwe/lyn/letty names, 7 notyet girls, Boofy authorship, 15 old headingless commits.

- `projects/hidden-gems/Shared/MovePose.luau` and
  `projects/hidden-gems/Client/MoveStride.luau`: the HL/LM map-tree copies of the two shared
  movement files were synced byte-for-byte to the BETA source so the movement fix reaches
  those places and the map parity guard does not gain a new diff. No map gameplay file was
  edited. `MovePoseRunner.luau` still differs in the map tree from the earlier pass 14 fix;
  that pre-existing parity drift is outside this round.

## Shot 11 provenance

Shot 11 stills are overexposed white. The tested commit `8231eeb9` already contains
`PickaxeJuice.CONFIG.flash = false` (from `c383d101` / `842eb61e`, pass 337) and the
second pass read no white transient flash; `PickaxeJuiceClient` guards the pooled
`HG_HitFlash` ball with `Juice.on("flash")`. The remaining `GemGradePost` BloomEffect
(`Intensity 0.32`, `Size 22`, `Threshold 1.35`) and `DayCycle` exposure are global and the
other shots read fine. The still capture/exposure path that produced the white shot 11
frames is the laptop proof harness (not in repo code), so no repo exposure value was
changed here. Next Play must take the shot 11 stills with the proof harness exposure/camera
fixed or the hour/lighting pinned; the repo keeps `flash = false` and the pickaxe source was
not edited.

## Tests written first

`scripts/test/test_movement_gait_r3.py` was added first and all 6 tests failed on the old
source:

1. gear-locked stride kills the jitter slide and puts walk/sprint/back/back-diagonal cadence
   in their bands, keeping walk contact/sole and fixing sprint contact/sole;
2. torso compensation restores planted lock, sprint sole and the rotated shot 05 W+A / S+A
   contact bands; the old torso-frame control slides and loses sole;
3. sprint pose speed ease reaches 90% in 0.45 s, walk start and slowing stay 0.14 s;
4. restore grace holds the shot 09 pose (old gate pop 1.02, new 0.0) and must stay under the
   0.255 / 0.204 row jump;
5. shot 11 provenance check (`PickaxeJuice flash = false`, laptop still capture not repo);
6. report, proof ledger TEST ONLY rows and board heading recorded.

After the fix the 6 tests pass. Old source-pin tests that encoded "RootJoint must not appear"
and "pinHips must not write C0" were updated for the intentional R3 read-only RootJoint
torso read and compensated hip C0 write (`test_move_stride`, `test_movement_play_fix`,
`test_movement_pass4` to `pass9`).

## Remaining failures / owed to Play

- Every row here stays **TEST ONLY**; no Studio Play frames exist from this cloud chat.
- Still owed to the laptop Play pass: fresh Studio Play frames on this commit for slide,
  cadence, sprint ease, sprint contact/sole, shot 05 W+A/S+A contacts, shot 09 raw one-frame
  jump and shot 11 readable stills; R6 rows 7 and 10 stay OPEN and the earlier owed Play
  rows remain owed.
- `bd8442aa` and `captures/movement-play-proof-r2-pass2/` are absent from origin/main; the
  second-pass numbers are handoff readings only.
- Final rebased tree: 3118 tests, 309 skipped, 0 gait R3 failures; remaining failures are
  outside the R3 lane on other streams' side:
  `test_hl_lm_parity` (2 failures: 44 vs 43 BETA client files after Round 14 phone UI, and
  Shop.luau differs), `test_project_tree` (GemkinGuidebook lookup missing after Round 14
  phone UI), `test_map_pass15_round10` (3 RushHud finite-guard pins) and `test_round6_audit`
  (RushHud pin) on the map/Round 14 side, and on the movement pass 17 side
  `test_movement_pass11` round 02 `test_round02_ease_heading_yaw_normalizes_wrapped_yaw`
  (round 03) and `test_movement_pass14` round 06 FOV ease pin (round 06); `test_every_push_posts` (named-red headingless pushes from other streams); and
  `test_the_boards_are_not_silent` (BOARD-BOOFY.md, Boofy side). The R3 `MovePose` and
  `MoveStride` map copies are synced to the rebased BETA source. `scripts/maintain.py
  --check --tests 3114`, `scripts/proof_ledger.py --check`, `scripts/baseline.py verify`
  and `scripts/queue_check.py` pass.
