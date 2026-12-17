# MOVEMENT-PLAY-PROOF-R2 - one laptop Play pass on latest origin/main

Updated shot list and measurement list for **one** real Studio Play pass on the newest
`origin/main` build. This replaces the round 16 to 20 checklist for the new gait and direction
wiring (movement audit passes 2 to 4). It keeps the structure of `docs/MOVEMENT-PLAY-PROOF.md`
and follows `docs/PLAY-PROOF-PROTOCOL.md`.

Repo/doc side only: **TEST ONLY**. No Studio from this chat, no game source edit, no save, no
publish. Do not touch `SAVE-LOCK.md`, `BOARD-BOOFY.md`, `RusticShapes.luau` or parked work. Run
this pass only when the SAVE-LOCK is free and the map-audit chat is not in Studio.

## 0. Rules for this pass

- One Studio call at a time. Wait for the reply before the next call.
- **One Play pass for the whole runbook.** Press Play once, run all shots in section 3 in that
  one session, and take five frames per shot. Never restart Play to hunt a better frame.
- Pull only 5 frames per shot, named `f01-<what>.jpg` to `f05-<what>.jpg`.
- Two timeouts in a row: stop, write `result: "blocked"` and `blocked_reason: "Studio not
  answering"`, and do not retry. Never write PASS for a blocked proof.
- No save and no publish during or after the pass.
- Record the commit tested (`git rev-parse --short HEAD`), the place/build version and the
  Studio owner chat in each `proof.md`.
- Proof folders: `captures/movement-play-proof-r2/<shot>/` with `proof.md`, `proof.json` and the
  five frames. Shot names are in section 3.
- Before capture, fix the proof camera so the nameplate card is out of frame or never covers
  the head or torso, and the full body from head to feet is visible. Side-on locked camera at
  knee or hip height, 90 degrees to travel, for stride, sole and lean reads. Re-shoot any frame
  with the nameplate over the body.
- Open the owner clips `8865` (8-direction), `8866` (sprint, crouch), `8867` (crouch, IK) and
  `8860` (pickaxe chop) beside the window for comparison.

## 1. Locked values and targets on latest origin/main

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked; must hold for **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| contact foot split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md`, pass 4 |
| stride per cycle | walk **4.08**, sprint **5.02** | `MovePose.STRIDE`, pass 4 |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85 (stock clip), back diagonals **0.80 [est], midpoint**, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` |
| scaled contact separation | forward 2.04/2.51, fwd diag 1.938/2.3845, back 1.53/1.8825, back diag 1.632/2.008 (walk/sprint) | pass 2 to 4 |
| `GAIT.reach` / leg length | **2.0** studs | `MovePose.GAIT.reach`, `StarterCharacter.rbxmx` |
| swing lift / sole rise | lift **55** degrees; sole **1.03 ±0.15** (0.88-1.18); forward sprint **1.167**, back walk **0.967** | `MovePose.GAIT.lift`, pass 4 |
| planted share target | **0.70** or better; planted foot slides **2%** of a body step or less; old Play fail **0.205 walk / 0.194 sprint** | `docs/PROOF-CONTRACT.md`, pass 4 |
| cadence `HG_StrideCadence` | forward 4.41/5.18; fwd diag 4.64/5.45; back 5.88/6.91; back diag **5.51/6.47** (walk/sprint; Play proof R2 fix, old 3.39/3.98 was the one-axis model) | pass 4, R2 fix |
| `HG_PoseDirection` | camera-relative heading, same names under any camera yaw on the flat plane; vertical camera reads screen-up (`flatYaw`) | pass 3, pass 4 round 03 |
| back reversal | steady backpedal **180** by design; no sustained **46** degrees off travel; heading ease 0.12 s | `docs/BACK-REVERSAL-NOTE.md` |
| sprint lean conflict | record both: repo truth 30-35, handoff 18-20, old Play about 15 | `docs/SPRINT-LEAN-CONFLICT.md` |
| known open records | one-frame `HG_Heading` lag behind `HG_PoseDirection`; forward-to-back stride pop **0.255 walk / 0.314 sprint**; back diagonal 0.80 `[est]`; lateral diagonal slide 0.7888 of diagonal speed | pass 4 rounds 05, 08, 11, 12 |
| pickaxe clip 8860 row 7 | contact frame 7 = 0.2333 s; head **+0.64** above sole, **+2.87** ahead of hip, at the seam; shoulder pitch +60 windup / -30 contact / -30 follow, roll -40 contact; grip 0 out / 45 forward, fist-to-handle **1.398** | `plans/CLIP-SPEC-v2.md` sec 4, passes 330-333 |
| reach study prediction | ~**5.14** above sole, ~**-0.04** torso ahead, ~**6.39** from seam — **comparison only, not a target** | `docs/PICKAXE-CONTACT-STUDY.md` |

**How to read each number.** Real speed = ground distance covered / time, not `WalkSpeed`.
Planted share = planted stance frames / all stance frames (0 to 1.00). Contact separation =
front-to-back foot distance at contact in studs. Planted foot slide = world XZ drift of the
planted foot while planted, as a share of one body step. Read proof attributes in Play where
they exist: `HG_PoseDirection`, `HG_StrideCadence`, `HG_StrideActive`, `HG_PoseLean`,
`HG_PoseSpeed`, `HG_Heading`, `HG_HeadingAngle`, `HG_MoveWalkSpeed`, `HG_Sprint`.

## 2. Shot table (one Play pass, five frames each)

| shot | proof folder | camera | frames f01 to f05 | main read |
| --- | --- | --- | --- | --- |
| 01-camera | `captures/movement-play-proof-r2/01-camera` | fixed clear proof camera | walk / sprint / strafe / back / crouch | nameplate out of frame all five, full body |
| 02-vertical-camera | `.../02-vertical-camera` | pitched straight down to the pole | rest / W / S / A / D | heading rows under vertical camera |
| 03-walk-gait | `.../03-walk-gait` | side-on, knee height | rest / contact / stance / swing sole / toe-off | planted share, contact 2.04, sole, cadence 4.41, speed 18 |
| 04-sprint-gait | `.../04-sprint-gait` | side-on, knee height | start / contact / swing sole / held 26 at 8 s / stop | planted share, contact 2.51, sole, cadence 5.18, speed 26 held 8 s |
| 05-rotated-camera | `.../05-rotated-camera` | camera yaw 90 degrees | W / S / W+A / S+A / A | camera-relative row names and scaled stride |
| 06-back | `.../06-back` | behind and slightly above | forward / reversal start / back mid / back contact / stop | back speed 18, 180 by design, heading ease, contact 1.53/1.8825, cadence 5.88/6.91 |
| 07-back-diagonal | `.../07-back-diagonal` | rear three-quarter | start / S+A walk / S+A sprint / S+D sprint / stop | 0.80 `[est]` row, contact 1.632/2.008, cadence 5.51/6.47, lateral slide <= 0.02 of a step |
| 08-strafe | `.../08-strafe` | front fixed | A / D / A held / D held / stand | stock clip kept, `HG_StrideActive` false, facing 0, lean/bank |
| 09-stride-pop | `.../09-stride-pop` | side-on, knee height | forward contact / first S frame / S steady / first S+A frame / S+A steady | stride offset pop 0.255 / 0.314 / 0.204 |
| 10-heading-lag | `.../10-heading-lag` | any | W steady / first W+A frame / W+A steady / first A frame / A steady | `HG_Heading` vs `HG_PoseDirection` lag |
| 11-pickaxe-contact | `.../11-pickaxe-contact` | over right shoulder at StarterRock seam | start / windup frame 4 / contact frame 7 / follow frame 12 / rest | pick head position, seam, grip, head up |

## 3. Shots, numbers, targets and pass/fail

### Shot 01 - proof camera and nameplate clearance

Frames: `f01-walk-clear.jpg`, `f02-sprint-clear.jpg`, `f03-strafe-clear.jpg`,
`f04-back-clear.jpg`, `f05-crouch-clear.jpg`.

| number | exact target | pass | fail |
| --- | --- | --- | --- |
| nameplate in frame | none in any of the five | card clear of head and torso in all five, full body visible | any frame has the card over head or torso, or body clipped |
| modes shown | walk, sprint, strafe, back, crouch | all five modes seen and named in `proof.md` | a mode missing |
| camera | side or clear angle, recorded height and angle | height and angle recorded | camera not recorded |

### Shot 02 - vertical-camera look

Pitch the camera straight down to the pole (or straight up), then press `W`, `S`, `A`, `D`
one at a time. Frames: `f01-pole-rest.jpg`, `f02-pole-W.jpg`, `f03-pole-S.jpg`,
`f04-pole-A.jpg`, `f05-pole-D.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| `HG_PoseDirection` under pole camera | W = `forward`, S = `back`, A = `left`, D = `right` | names match every input | any input reads `forward` (old collapse fault) |
| S under pole camera | keeps camera facing, `back` row, no 180 spin | heading row `back`, body faces camera | body spins or reads `forward` |
| A / D under pole camera | strafe keeps camera facing, stock clip | facing 0 degrees, stock clip | wrong row or body turns |

### Shot 03 - walk gait: planted share, contact separation, swing sole, cadence

Flat open ground, side-on locked camera, knee height. Hold `W` for 8 s straight. Record ground
distance and time, planted frames, foot positions at contact, mid stance, swing peak and
toe-off, and the attributes. Frames: `f01-walk-rest.jpg`, `f02-walk-contact.jpg`,
`f03-walk-stance.jpg`, `f04-walk-swing-sole.jpg`, `f05-walk-toeoff.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| real walk speed | **18** locked (older Play recorded 17.0) | 17.5 to 18.5 over 8 s | outside 17.5 to 18.5 |
| planted share | **0.70** or better | >= 0.70 on both feet, no visible slide | < 0.70 |
| planted foot slide | <= **2%** of one body step | <= 0.02 of a step | > 0.02 of a step |
| contact separation | **2.04** studs | 1.90 to 2.18 | outside 1.90 to 2.18 |
| swing sole rise | **1.03 ±0.15** (0.88 to 1.18) studs; lift 55 degrees | inside 0.88 to 1.18 | outside 0.88 to 1.18 |
| `HG_StrideCadence` | **4.41** cycles/s (0.227 s) | 4.3 to 4.5 | outside 4.3 to 4.5 |
| `HG_PoseDirection` / `HG_StrideActive` | `forward` / active | true | wrong row or inactive |
| hip / torso lean | record; older pass hips ±6, torso ±10, walk lean about 3 | recorded | not recorded |
| stop after release | stops with no slide, `HG_StrideActive` false | no visible slide | slides or stays active |

### Shot 04 - sprint gait and sprint speed hold 26 for 8 s

Same camera. Hold `Shift+W` for 8 s straight. Sample speed each second and read the rest.
Frames: `f01-sprint-start.jpg`, `f02-sprint-contact.jpg`, `f03-sprint-swing-sole.jpg`,
`f04-sprint-held-8s.jpg`, `f05-sprint-stop.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| sprint speed held **8 s** | **26** locked, held the whole 8 s | 25.5 to 26.5 at every sample across 8 s; old fault 28.5 down to 6.1 does not return | drops or spikes outside 25.5 to 26.5 at any sample |
| sprint gear start / ease | 25.5 start, 0.45 s ease | recorded at start | not per lock |
| planted share | **0.70** or better | >= 0.70 on both feet | < 0.70 |
| planted foot slide | <= **2%** of one body step | <= 0.02 of a step | > 0.02 of a step |
| contact separation | **2.51** studs | 2.35 to 2.67 | outside 2.35 to 2.67 |
| swing sole rise | **1.03 ±0.15**; forward sprint **1.167** | inside 0.88 to 1.18; flag if within 0.02 of 1.18 | outside 0.88 to 1.18 |
| `HG_StrideCadence` | **5.18** cycles/s (0.193 s) | 5.0 to 5.3 | outside 5.0 to 5.3 |
| lean | record mean and peak; repo truth 30-35, handoff 18-20, old Play about 15; `HG_PoseLean`, `HG_PoseSpeed`, FOV 70 -> 78 | both reads recorded | not recorded |
| stop after release | returns to rest, `HG_StrideActive` false, no slide | clean stop | slides or stays active |

### Shot 05 - rotated-camera direction rows

Turn the camera yaw about **90 degrees** on the flat plane (menu or right-stick turn, not a
script). Then press `W`, `S`, `W+A`, `S+A`, `A` from rest, one at a time. Frames:
`f01-yaw90-W.jpg`, `f02-yaw90-S.jpg`, `f03-yaw90-WA.jpg`, `f04-yaw90-SA.jpg`,
`f05-yaw90-A.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| `HG_PoseDirection` under yaw 90 | W = `forward` (1.00), S = `back` (0.75), W+A = `forwardLeft`/`forwardRight` (0.95), S+A = `backLeft`/`backRight` (0.80), A = `left` (0.85 stock) | names match the camera-relative table, not world axes | any W reads `right`/`left` or S reads a side row (old world-axis fault) |
| contact separation W / S / W+A / S+A | 2.04 / 1.53 / 1.938 / 1.632 (walk, from 1.00 / 0.75 / 0.95 / 0.80 rows) | within ±0.15 studs of each | outside ±0.15 studs |
| `HG_Heading` vs `HG_PoseDirection` | same name in steady motion | agree | disagree beyond the known one-frame lag |

### Shot 06 - back straight line (`S`)

Frames: `f01-fwd.jpg`, `f02-reversal-start.jpg`, `f03-back-mid.jpg`,
`f04-back-contact.jpg`, `f05-settle-stop.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| real back speed | **18** locked, no backward sprint (`HG_Sprint = false`) | 17.5 to 18.5, no sprint | outside range or sprint starts |
| reversal | heading eases 0.12 s; steady backpedal **180** facing-vs-travel by design; no sustained **46** off travel | heading eases and settles; no sustained 46 residual | sustained 46 residual or a 180 spin |
| `HG_PoseDirection` / row | `back`, kept row 0.75 | true | other row |
| contact separation | **1.53** studs | 1.40 to 1.66 | outside 1.40 to 1.66 |
| `HG_StrideCadence` | **5.88** cycles/s | 5.7 to 6.1 | outside 5.7 to 6.1 |
| `walkReverse` | walk clip reversed, rate -1.24 | seen reversed | forward clip |

### Shot 07 - back diagonal 0.80 `[est]` row and lateral slide

From rest press `S+A` (walk) and then `Shift+S+A`, then `Shift+S+D`. Frames:
`f01-bd-rest.jpg`, `f02-bd-WA-walk.jpg`, `f03-bd-SA-sprint.jpg`, `f04-bd-SD-sprint.jpg`,
`f05-bd-stop.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| `HG_PoseDirection` | `backLeft` / `backRight`; kept row **0.80 [est]** | name and row match | other row |
| contact separation | walk **1.632**, sprint **2.008** studs | within ±0.15 of each (this is the first real read of an `[est]` row; record the value even on a near miss) | outside ±0.15 studs |
| `HG_StrideCadence` (back diagonal) | **5.51** walk / **6.47** sprint cycles/s on the 2D travel line (Play proof R2 fix; old 3.39 / 3.98 was the one-axis model) | 5.3 to 5.7 walk; 6.2 to 6.7 sprint | outside those bands |
| lateral diagonal slide | **<= 0.02** of a step (<= 0.02 studs at the contact lock; Play proof R2 measured 0.878-1.058 studs before the 2D travel-line fix) | <= 0.02 of a step, no visible sideways slide | > 0.02 of a step or visible sideways slide |
| facing | body keeps camera facing plus ±10 deg side lean; `SIDE_LEAN` 10 | facing stays on camera | body turns to face travel |

### Shot 08 - strafes keep the stock clip

Frames: `f01-strafe-A.jpg`, `f02-strafe-D.jpg`, `f03-strafe-A-held.jpg`,
`f04-strafe-D-held.jpg`, `f05-stand.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| `HG_StrideActive` | false on pure strafe (along-share 0.1736 below 0.5 gate) | inactive, stock R6 strafe clip plays | active (MoveStride wrote hips) |
| `HG_PoseDirection` | `left` / `right`; facing 0 degrees from camera, side lean ±10 deg | true | wrong row or body turns to face travel |
| speed | **18** walk | 17.5 to 18.5 | outside range |
| lean / bank | lean <= **10** deg, bank <= **8** deg | inside limits | outside limits |
| return to stand | clean stop and stand | clean | slide or stuck strafe |

### Shot 09 - stride-pop look

Side-on knee height. From rest press `W` to steady walk, then `S` (forward-to-back), then stop
and press `S+A` (forward-to-backLeft). Frames: `f01-pop-fwd-contact.jpg`,
`f02-pop-S-first.jpg`, `f03-pop-S-steady.jpg`, `f04-pop-SA-first.jpg`,
`f05-pop-SA-steady.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| forward-to-back offset jump | recorded record **0.255 walk / 0.314 sprint** at stride offset (Play proof R2 fix pins the clip Transform, keeps the phase and eases the axis; Play R2 read 1.29) | observed pop back at the recorded 0.255 / 0.314, no 1.29 snap, body pose holds | above the recorded pop or body pose breaks |
| forward-to-backLeft jump | recorded **0.204 walk** (Play R2 read 0.85) | observed pop back at the recorded 0.204 | above the recorded pop |
| look decision | one Play look for the owner decision | written in `proof.md` with "reads wrong / not visible" | not recorded |

A visible short snap at the direction change is the known record, not a code fail. Fail only if
the foot jumps much larger than recorded or the body breaks pose.

### Shot 10 - one-frame heading lag (proof attribute record)

Change direction from steady `W` to `W+A`, then to `A`, and read on the change frame. Frames:
`f01-lag-W.jpg`, `f02-lag-WA-first.jpg`, `f03-lag-WA-steady.jpg`,
`f04-lag-A-first.jpg`, `f05-lag-A-steady.jpg`.

| number | target | pass | fail |
| --- | --- | --- | --- |
| `HG_Heading` vs `HG_PoseDirection` on the change frame | known record: `HG_Heading` shows the previous frame, `HG_PoseDirection` shows the new one; same name from the next frame | lag is at most one frame and they agree in steady motion | they disagree for more than one frame or stay stale |

### Shot 11 - pickaxe clip 8860 contact frame 7

Stand flat at a StarterRock seam, facing it (standoff about the same as the old proof, facing
dot ~0.93), pickaxe equipped in the right hand, over-the-right-shoulder camera so the pick head,
fist, hip line and seam hit point are all readable. One real left click. Contact is frame 7 =
**0.2333 s**; the swing is 20 frames at 30 fps, one hit per click, raise frame 4, contact frame
7, follow frame 12, rest frame 20. Frames: `f01-pick-start.jpg`, `f02-pick-raise-f4.jpg`,
`f03-pick-contact-f7.jpg`, `f04-pick-follow-f12.jpg`, `f05-pick-rest.jpg`.

| number at contact frame 7 | target | pass | fail |
| --- | --- | --- | --- |
| pick head above planted sole | **+0.64** studs (clip 8860 row 7) | read within ±0.15 studs of +0.64 | outside ±0.15; old Play +4.98 was FAIL |
| pick head ahead of hip line | **+2.87** studs (clip row 7) | read within ±0.15 of +2.87 | outside ±0.15; old Play +1.78 was FAIL |
| seam distance | at the seam hit point, shorter than the old **5.40** read (study floor about 3.03 under the old standoff) | clearly closer to the seam than 5.40, crack appears on the seam face | >= 5.40 or farther from the seam |
| grip | `Right Arm` -> `Handle`, fist-to-handle **1.398** studs, constant | constant 1.398 in all five samples | changes or drops |
| head up | pick head above the fist in all five samples, shaft upright in fist | head above hand all five | head below hand or flat across chest |
| timing and hit | contact frame 7 at **0.2333 s**, one click one hit, `MineStr` 0 -> 1, Stage INTACT -> CRACKED, `LastRefusal` empty | all match | one hit chains, wrong time or no crack |
| shoulder pose at frames 4 / 7 / 12 | pitch **+60 / -30 / -30**; roll **0 / -40 / 0**; `HG_SwingElbow` -45, `HG_SwingWrist` +10, `HG_SwingRootTwist` +30 at contact; cleared at rest | values read in range | values off or attributes stuck |
| no trail / aura, pickaxe stays in right hand | none | true | trail, aura or hand drop |

**Reach study comparison only (not a target).** `docs/PICKAXE-CONTACT-STUDY.md` predicts the
shipped pose reads ~**5.14** studs above the sole, ~**-0.04** studs ahead of the hip in the
torso frame, and ~**6.39** studs from the recorded seam hit point (about ±0.3 studs
uncertainty). Write these beside the Play read for context. Do not pass or fail against them;
the targets are the clip row 7 values above. Rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN
until this Play read passes.

## 4. Result and close-out

1. Every shot folder holds `proof.md`, `proof.json` and exactly five frames `f01` to `f05`.
2. `proof.json` keeps the fields of `docs/MOVEMENT-PLAY-PROOF.md` plus the shot's measurement
   keys: `pose_direction`, `stride_cadence`, `stride_active`, `planted_share`,
   `contact_separation_studs`, `swing_sole_studs`, `real_speed_studs_s`, `stride_pop_studs`,
   `pick_head_above_sole_studs`, `pick_head_ahead_hip_studs`, `seam_distance_studs`,
   `fist_to_handle_studs`, `head_above_hand_studs`, `nameplate_in_frame`.
3. Each result is `pass`, `fail` or `blocked`, honestly. Record the measured value on fail.
   No PASS for a blocked proof. Two timeouts stop the pass with `Studio not answering`.
4. One board heading (`BOARD-BUFFY.md`) reports the pass: commit, place version, shot folders,
   frame names and the measured numbers. Mark only what the frames and reads show.
5. No game source edit, no save, no publish, no locked value changed, no existing proof file
   overwritten.
