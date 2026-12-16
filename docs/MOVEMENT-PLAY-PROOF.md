# MOVEMENT-PLAY-PROOF - movement rounds 16 to 20 on the R6 rig

Runbook for the PC/laptop Play proof of movement rounds 16 to 20 on the stock R6 rig, compared
with the owner's MP4 clips: `8865` (Realistic 8 Directional Movement), `8866` (natural sprint and
crouch/crawl transitions), `8867` (crouch and IK foot placement) and `8868` (IK foot, health,
landing). It follows `docs/PLAY-PROOF-PROTOCOL.md`.

This runbook is repo-only work. Do not edit game source code in this proof. Do not edit `src`,
`SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked work, `RusticShapes.luau` or any file owned by the
Movement Audit Pass 1 chat. No save and no publish.

One chat owns Studio at a time. The map audit chat owns Studio, so the tester confirms no other
chat is using Studio before each Play pass. Never run two chats in Studio at once. Follow the
protocol: one Studio call at a time, one Play pass per proof, five frames per clip, and stop after
two timeouts with result `blocked` and `blocked_reason` = `Studio not answering`.

## 1. Locked values and open faults

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked; recorded R6 Play **17.0** | `docs/BASELINE-MOVEMENT.md`, `docs/R6-ACCEPTANCE.md` |
| sprint speed | **26** locked; recorded R6 Play **26.1** | `docs/BASELINE-MOVEMENT.md`, `docs/R6-ACCEPTANCE.md` |
| R6 rig | `Humanoid.RigType = R6`, 7 stock parts, no R15 parts, no extra blocks | `docs/R6-ACCEPTANCE.md` row 1 |
| walk and run visible | stock R6 walk and run show real stride frames | `docs/R6-ACCEPTANCE.md` row 6 |
| planted share / feet slide | open fault **0.70**; pass 196 foot slide ratios **walk 0.97, run 0.95**; planted foot slides 2% or less | `buffy-notes.md` section 6, `docs/PROOF-CONTRACT.md`, `BOARD-BUFFY.md` |
| back reversal | open fault **46 degrees off travel**; clip shows body turning to face travel, locked baseline keeps camera facing and reverses the walk clip (steady backpedal 180 by design) | `buffy-notes.md` section 6, `docs/BACK-REVERSAL-NOTE.md` |
| lean at rest | **0 degrees**; the old 4 degree rest lean was fixed | `docs/MOVE-FIX-173.md` |
| lean in motion | grows with speed, returns to **0** on release | `buffy-notes.md` section 6 |
| proof camera / nameplate | open fault: nameplate card over the head hides proof; move the capture camera so the nameplate is out of frame | `buffy-notes.md` section 6 |
| recorded Play measures | sprint lean **31.6 mean / 32 peak**, hips **±6**, torso **±10**, stride separation **walk 3.48 / sprint 3.83** | `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md` |
| sprint gear | starts **25.5 studs/s**, ease **0.45 s** | `plans/MOVEMENT-CLOSE-READ.md` |
| field of view | **70 -> 78** over 0.4 s, sprint only | `plans/MOVEMENT-CLOSE-READ.md` |
| heading ease | **0.12 s** short-arc heading blend; yaw 90% in **0.18 s** | R6 audit round 19 `3398d9b`, `docs/MOVE-POSE.md` |
| crouch | `HG_Stance = crouch`, speed **10**, stance target height **3.2** studs; R6 pose print **3.56** studs | `plans/CLIMB-CROUCH.md`, `StancePoseRunner` |
| prone | height **1.0** stud target; R6 pose print **1.20** studs; speed **6** | `plans/CLIMB-CROUCH.md`, `StancePoseRunner` |

**Recorded conflict on sprint lean.** The repo truth is **30 to 35 degrees**, measured **31.6
mean / 32 peak PASS** (`plans/MOVEMENT-CLOSE-READ.md`, `docs/R6-ACCEPTANCE.md`,
`BOARD-BUFFY.md`). The handoff's second read says **18 to 20 degrees** and calls 32 too much
(`buffy-notes.md` section 4). Record **both** reads in rounds 18 and 20. Do not change the locked
baseline speeds **18** and **26** and do not change a pose number without Master's ruling.

**Locked baseline items.** Do not change `MovePoseRunner.turn`, `walkReverse`,
`turnAlign.RigidityEnabled` or the walk clip id (`docs/BASELINE-MOVEMENT.md`). The direction
conflict between "keep facing" and "turn to move direction" is recorded in
`plans/hidden-gems-streams.md`; record what Play shows and do not edit the baseline code.

## 2. Before the Play pass

1. Confirm one Studio owner. The map audit owns Studio; wait or do repo-only work until free.
2. Open the newest saved PC place in Studio and press Play. Confirm the live character is the
   stock R6 body: `Humanoid.RigType = R6`, 7 stock parts, no R15 parts, no extra blocks.
3. Open the owner's MP4 clips `8865`, `8866`, `8867` and `8868` beside the Play window.
4. Use flat open ground in the spawn plaza, clear of props, slopes and stairs.
5. **Fix the proof camera before capture.** Move the camera so the nameplate card over the head
   is out of frame or never covers the head or torso. Keep the full body visible from head to
   feet. For stride and lean use a locked side-on camera at knee or hip height, 90 degrees to
   travel (`plans/RUN-CYCLE.md`). If the nameplate enters frame, move the camera and re-shoot
   before saving. Never save a proof frame with the nameplate over the body.
6. Start one screen recording per round or clip. Keep the recording running for the whole round;
   never restart Play just to hunt for a better frame.
7. Read the numbers from Play and write them beside the frame:
   - **real speed:** ground distance covered divided by time over at least 8 s. Read the true
     speed from the ground the body covered, not `WalkSpeed` alone
     (`plans/MOVEMENT-CLOSE-READ.md`).
   - **planted share:** share of stance frames where the planted foot does not move on the
     ground, from 0 to 1.00. 1.00 means fully planted.
   - **stride separation:** front-to-back foot distance at contact, in studs.
   - **reversal angle:** angle between the body heading and the travel direction after a
     reversal, in degrees off travel.
   - **lean degrees:** hip X and torso/neck angle off vertical, plus `HG_PoseLean` and
     `HG_PoseSpeed` where readable.
   - **hip / torso:** hip X and torso or neck degrees.
   - **frames:** the exact five frame names in each round below.

## 3. Proof folder and file shape

Use these exact folders and clip names:

| round | proof folder | clip name |
| --- | --- | --- |
| 16 | `captures/movement-r6/round-16` | `movement-r6-round-16` |
| 17 | `captures/movement-r6/round-17` | `movement-r6-round-17` |
| 18 | `captures/movement-r6/round-18` | `movement-r6-round-18` |
| 19 | `captures/movement-r6/round-19` | `movement-r6-round-19` |
| 20 | `captures/movement-r6/round-20` | `movement-r6-round-20` |

Each folder holds `proof.md`, `proof.json` and the five frames `f01-...jpg` to `f05-...jpg`.
Use exactly five frames per clip.

`proof.md` is short and holds: commit, place or build version, change tested, Play pass count
(1), clip name, the five frame names, the measured readings table, what was seen, what was not
seen, and the result (`pass`, `fail` or `blocked`).

`proof.json` follows `docs/PLAY-PROOF-PROTOCOL.md`:

```json
{
  "proof": "movement-r6-round-16",
  "commit": "<commit tested>",
  "date_utc": "<UTC timestamp>",
  "change": "planted share / feet slide at 0.70: stride vs speed and ground lock",
  "clip": "movement-r6-round-16",
  "frames": ["f01-stand-rest.jpg", "f02-walk-plant.jpg", "f03-walk-toeoff.jpg", "f04-sprint-plant.jpg", "f05-stop-rest.jpg"],
  "measurements": {
    "mode": "walk and sprint",
    "real_speed_studs_s": {"walk": 0.0, "sprint": 0.0},
    "planted_share": {"walk": 0.0, "sprint": 0.0},
    "stride_separation_studs": {"walk": 0.0, "sprint": 0.0},
    "ground_lock_drift_studs": 0.0,
    "hip_deg": 0.0,
    "torso_deg": 0.0,
    "nameplate_in_frame": false
  },
  "saw": ["what the frames and readings show"],
  "did_not_see": ["what the frames and readings do not show"],
  "play_passes": 1,
  "studio_calls": 5,
  "timeouts": 0,
  "result": "pass",
  "notes": "One Play pass; five frames per clip."
}
```

Add only the measurement keys that belong to the round. If the proof stops on two timeouts, set
`"result": "blocked"` and `"blocked_reason": "Studio not answering"`. Never write PASS for a
blocked proof.

## 4. Rounds

### Round 16 - planted share / feet slide at 0.70

**Fault to check:** feet slide and planted share at 0.70 (stride vs speed, ground lock).

**What to do in Play:**

1. Use the side-on locked camera at knee height, 90 degrees to travel, feet fully in shot,
   nameplate out of frame.
2. Confirm walk speed 18 and sprint speed 26 on the flat floor.
3. Walk: hold `W` for 8 s in a straight line. Record ground distance and time, real speed, foot
   positions at contact, stance and toe-off, and the planted share. Release and wait until rest;
   check the character stops without sliding.
4. Sprint: hold `Shift+W` for 8 s in a straight line. Record the same reads. Confirm 26 holds for
   the whole 8 s. The open speed-hold fault in `plans/MOVEMENT-CLOSE-READ.md` recorded 28.5,
   22.8, 19.1, 18.1, 17.3, 9.7, 7.5, 6.1 with WalkSpeed held at 26; record what this pass shows.
5. Compare the walk frame with `8865` and the sprint frame with `8866`.

**Numbers to read and expected values:**

| number | how to read | expected from repo docs |
| --- | --- | --- |
| real speed | ground distance / time over 8 s | walk **18** locked (recorded **17.0**); sprint **26** locked (recorded **26.1**); 26 holds 8 s |
| planted share | planted stance frames / all stance frames | near **1.00** (100%), no visible slide; handoff fault **0.70**; pass 196 ratios **walk 0.97, run 0.95**; planted foot slides 2% or less |
| stride separation | front-to-back foot distance at contact, studs | recorded Play **walk 3.48, sprint 3.83**; clip strip `RUN-CYCLE`: **3.96** walk per cycle (1.98 per step), **5.02** run per cycle (2.51 per step) |
| ground lock | planted foot world XZ motion while planted; stop after release | **0** studs of planted-foot drift; no slide on stop; body stays grounded |
| hip / torso | hip X and torso or neck degrees | recorded PASS hips **±6**, torso **±10** |
| frames | five exact names below | all five saved |

**Exact five frames** in `captures/movement-r6/round-16`:

| frame | what it shows |
| --- | --- |
| `f01-stand-rest.jpg` | idle at rest on the flat floor before the walk, full body, nameplate out of frame |
| `f02-walk-plant.jpg` | walk contact with the planted foot on the floor, side-on |
| `f03-walk-toeoff.jpg` | walk late stance or toe-off, stride separation visible |
| `f04-sprint-plant.jpg` | sprint contact, planted foot, 26 studs/s held |
| `f05-stop-rest.jpg` | after release, back at rest, no slide |

Result rule: PASS when planted share is near 1.00 with no visible slide, walk real speed is near
17 to 18, sprint real speed is near 26 and holds for 8 s, stride separation and hip/torso are
recorded, and all five frames are saved. Record the measured value on fail.

### Round 17 - back reversal 46 degrees off travel

**Fault to check:** back reversal at 46 degrees off travel (turn responsiveness on reversal).

**What to do in Play:**

1. Use a camera behind and slightly above or to the side so body heading is visible; nameplate
   out of frame.
2. On flat ground, hold `W` for about 1 s, then press `S` to reverse and hold it. Record heading,
   travel direction, `HG_HeadingAngle`, the largest angle off travel around the reversal, and the
   time to align.
3. Release to rest. Then test strafe `A` and `D` (sidestep without turning) and forward-diagonal
   `W+A`.
4. Compare with the 8-direction movement clip `8865`.

**Numbers to read and expected values:**

| number | how to read | expected from repo docs |
| --- | --- | --- |
| reversal angle | angle between heading and travel direction at and after the reversal, degrees off travel | **no sustained 46 degrees off travel**; under the locked v635 baseline `S` keeps the camera facing and reverses the walk clip, so steady backpedal is **180 degrees by design**; heading eases the short arc over **0.12 s** (`HG_HeadingAngle`, R6 audit round 19); yaw 90% in **0.18 s**; clip shows the body turning to face travel (`docs/BACK-REVERSAL-NOTE.md`) |
| heading / facing | body yaw against camera forward | forward **0 degrees**; `S` stays on **0 degrees**, camera facing, no 180 degree spin; `A`/`D` stays **0 degrees** sidestep; `W+A` **45 degrees**; only forward-diagonal turns the body (`docs/BASELINE-MOVEMENT.md`) |
| back speed | `HG_MoveWalkSpeed` and real speed on `S` | walk **18**; no backward sprint (`HG_Sprint = false`); do not change 18 or 26 |
| strafe lean / bank | sidestep hip bank and lean | lean at most **10 degrees**; bank at most **8 degrees**; waist twist at most **10 degrees** |
| frames | five exact names below | all five saved |

Record the direction conflict in `plans/hidden-gems-streams.md`: baseline says S and A/D keep
the camera facing, later notes say the body turns toward the move direction. Record what Play
shows; do not change the locked baseline code.

**Exact five frames** in `captures/movement-r6/round-17`:

| frame | what it shows |
| --- | --- |
| `f01-walk-forward.jpg` | forward walk at heading 0 degrees before the reversal |
| `f02-reversal-start.jpg` | first frame of the `S` reversal, heading and travel visible for the angle read |
| `f03-back-walk.jpg` | backpedal mid-stride, body facing camera, no spin |
| `f04-strafe-left.jpg` | `A` sidestep, lean at most 10 degrees, no turn |
| `f05-settle-stop.jpg` | after release, settled and stopped |

Result rule: PASS when there is no sustained 46 degree off-travel residual, the heading eases the
short arc and settles, back speed is 18 with no backward sprint, strafe facing and bank meet the
baseline, and all five frames are saved. Steady backpedal 180 degrees facing-vs-travel is expected
under the locked v635 baseline; see `docs/BACK-REVERSAL-NOTE.md`. Record the measured value on fail.

### Round 18 - lean at rest, lean growing with speed, return to 0 on release

**Fault to check:** permanent lean at rest vs lean growing with speed and returning to 0 on
release.

**What to do in Play:**

1. Use a side-on locked camera at hip or knee height so the head, chest and hip line against
   vertical is visible; nameplate out of frame.
2. Stand still at rest. Record lean degrees, `HG_PoseLean` and `HG_PoseSpeed`. Expected 0 degrees
   and an upright body.
3. Walk with `W` and record lean at the start and at steady walk.
4. Sprint with `Shift+W` and record lean through acceleration and while held at 26. Record mean
   and peak lean over several strides, hip X, neck X or torso degrees, and FOV if readable.
5. Release all movement keys. Record lean during deceleration and after the stop, and the time
   until it returns to 0 degrees.
6. In the same Play pass, test strafe `A`/`D` and back `S` lean and bank, and confirm each returns
   to 0 on release.
7. Compare walk, sprint and strafe frames with `8865` and `8866`.

**Numbers to read and expected values:**

| number | how to read | expected from repo docs |
| --- | --- | --- |
| lean at rest | side view, `HG_PoseLean`, `HG_PoseSpeed` | **0 degrees**, `HG_PoseLean = 0`, `HG_PoseSpeed = 0`; the old 4 degree rest lean is fixed (`docs/MOVE-FIX-173.md`) |
| lean growth | lean at walk and at sprint, mean and peak | grows with speed from 0; walk close read **3-5 degrees** (`buffy-notes.md`), walk table **3 degrees** (`plans/RUN-CYCLE.md`); run close read **8-12 degrees** (`buffy-notes.md`), **8-10 degrees** (`plans/MOVEMENT-CLOSE-READ.md`), run strip **12 ± 4** (`plans/RUN-CYCLE.md`); record what is measured |
| sprint lean conflict | sprint lean mean and peak | **record both:** repo truth **30-35 degrees**, measured **31.6 mean / 32 peak PASS** (`plans/MOVEMENT-CLOSE-READ.md`, `docs/R6-ACCEPTANCE.md`); handoff's second read **18-20 degrees** (`buffy-notes.md` section 4). Do not change locked speeds 18 and 26 |
| return to 0 on release | lean after stop and time to settle | returns to **0 degrees** on release; pose speed ease 0.14 s, angle ease 0.10 s, facing 0.18 s, sprint amount 0.20 s (`docs/MOVE-POSE.md`); sprint gear ease 0.45 s (`plans/MOVEMENT-CLOSE-READ.md`) |
| hip / torso | hip X and torso or neck degrees | recorded PASS hips **±6**, torso **±10**; pass 180 read hip X **32.0**, neck X **-32.0** (head level), FOV **73.0** moving up |
| FOV | FOV during sprint and walk | **70 -> 78** over 0.4 s, sprint only |
| strafe / back lean | side view | sidestep lean at most **10 degrees**, bank at most **8 degrees**; back lean recorded and returns to 0 |

**Exact five frames** in `captures/movement-r6/round-18`:

| frame | what it shows |
| --- | --- |
| `f01-rest-lean0.jpg` | standing at rest, upright, lean 0 degrees |
| `f02-walk-lean.jpg` | steady walk side view with lean visible |
| `f03-sprint-lean.jpg` | sprint side view at held 26 studs/s with lean visible |
| `f04-release-lean.jpg` | during release or at the stop, lean returning toward 0 |
| `f05-rest-lean0-after.jpg` | back at rest after release, lean 0 degrees again |

Result rule: PASS when rest lean is 0 degrees, lean grows with speed and returns to 0 on release,
hip/torso and FOV are recorded, both sprint lean reads are recorded, and all five frames are
saved. Record the measured value on fail.

### Round 19 - proof camera / nameplate out of frame with walk, sprint, strafe, back, crouch

**Fault to check:** proof camera and nameplate card over the head hide the proof.

**What to do in Play:**

1. Before capture, fix the proof camera. Move the camera so the nameplate card over the head is
   out of frame or never over the head or torso. Keep the full body visible head to feet. Neutral
   light, no HUD over the body. Confirm the clear view in the live viewport before saving any
   frame. If the nameplate enters frame, move the camera and re-shoot.
2. In one Play pass, capture one frame of each mode: walk `W`, sprint `Shift+W`, strafe `A`/`D`,
   back `S`, and crouch. On desktop `C` cycles stand -> crouch -> prone -> stand in PlayerMoves
   (`docs/CONTROLS.md`). Take the crouch frame while `HG_Stance = crouch`. Return to stand after.
3. Read the mode numbers and compare the frames with `8865` (walk and strafe), `8866` (sprint
   and crouch transitions) and `8867` (crouch).
4. Record the camera height, side or angle used, and `nameplate_in_frame` as false only if the
   nameplate is clear of all five frames.

**Numbers to read and expected values:**

| number | how to read | expected from repo docs |
| --- | --- | --- |
| nameplate in frame | check each of the five frames | **no** in all five; no card over the head or torso; full body visible |
| walk | speed, stride, lean | locked 18 (recorded 17.0); stride separation recorded 3.48; lean rest 0, walk 3-5 degrees close read or 3 degrees table |
| sprint | speed, stride, lean | locked 26 (recorded 26.1); stride separation recorded 3.83; record both sprint lean reads (repo 30-35, measured 31.6 mean / 32 peak; handoff 18-20) |
| strafe | facing, lean, bank | body faces camera 0 degrees, no turn; lean at most 10 degrees, bank at most 8 degrees; walk 18 |
| back | facing, speed, reversal | `S` faces 0 degrees, no 180 spin; walk 18, no backward sprint; no sustained 46 degrees off travel (steady backpedal 180 by design, `docs/BACK-REVERSAL-NOTE.md`) |
| crouch | `HG_Stance`, `HG_StanceSpeed`, pose height, torso tilt | `HG_Stance = crouch`; speed **10**; stance target height **3.2** studs; R6 pose height print **3.56** studs (`StancePoseRunner`); torso tilt **12 degrees** forward; neck **8 degrees**; prone height **1.0** target / **1.20** R6 pose print, speed **6**; stand restores **5.0** |
| frames | five exact names below | all five saved |

**Exact five frames** in `captures/movement-r6/round-19`:

| frame | what it shows |
| --- | --- |
| `f01-camera-walk-clear.jpg` | walk frame with full body visible and nameplate out of frame |
| `f02-camera-sprint-clear.jpg` | sprint frame clear of nameplate |
| `f03-camera-strafe-clear.jpg` | strafe frame clear of nameplate |
| `f04-camera-back-clear.jpg` | back frame clear of nameplate |
| `f05-camera-crouch-clear.jpg` | crouch frame clear of nameplate, `HG_Stance = crouch` |

Result rule: PASS when all five frames show the full body with no nameplate in frame, the camera
clearance is recorded, and the mode reads are recorded. Record the camera change and any frame
that still shows the nameplate on fail.

### Round 20 - final check for walk, sprint, strafe, back and crouch

**Fault to check:** final pass over the four rounds' checks for walk, sprint, strafe, back and
crouch, with the open faults closed or recorded.

**What to do in Play:**

1. One Play pass on flat ground with the proof camera fixed clear of the nameplate. Run the five
   modes in order: walk `W`, sprint `Shift+W`, strafe `A`/`D`, back `S` with one reversal, crouch
   `C` and a short crouch walk. Return to stand.
2. Record for every mode: real speed, planted share, stride separation, lean degrees, hip and
   torso degrees, reversal angle for back, and `nameplate_in_frame`.
3. Compare every mode frame with the owner's MP4 clips: `8865` walk and strafe, `8866` sprint and
   crouch transitions, `8867` crouch, `8868` stance and landing reference.
4. Confirm the locked speeds 18 and 26 are unchanged and no game source was edited.
5. Record both sprint lean reads again if round 18 did not already settle them.

**Numbers to read and expected values:**

| mode | real speed | planted share | stride separation | lean / hip / torso | other expected from repo docs |
| --- | --- | --- | --- | --- | --- |
| walk | **18** locked (recorded 17.0) | near **1.00** (fault 0.70; pass 196 ratio 0.97) | recorded **3.48** (clip strip 3.96 per cycle / 1.98 per step) | rest 0; walk 3-5 close read, 3 table; hips ±6, torso ±10 | stock R6 walk visible; full body, no nameplate |
| sprint | **26** locked (recorded 26.1, holds 8 s) | near **1.00** (pass 196 ratio 0.95) | recorded **3.83** (clip strip 5.02 per cycle / 2.51 per step) | record both: repo 30-35 (measured 31.6 mean / 32 peak PASS) and handoff 18-20; hips ±6, torso ±10 | FOV 70 -> 78; sprint gear starts 25.5, ease 0.45 s; no backward sprint |
| strafe | **18** | near **1.00** | record measured value (no recorded strafe separation in repo docs) | facing 0 degrees, sidestep lean at most 10, bank at most 8, stride kept 0.85 | body keeps facing, no spin; `A`/`D` |
| back | **18**, no backward sprint | near **1.00** | record measured value | no sustained **46 degrees off travel** (steady backpedal 180 by design, `docs/BACK-REVERSAL-NOTE.md`); facing 0 degrees, no 180 spin | WalkAnim reversed rate -1.24; heading ease 0.12 s; yaw 0.18 s |
| crouch | **10** (`HG_StanceSpeed`) | record from crouch walk | record measured value | crouch `HG_Stance = crouch`; torso tilt 12 degrees forward, neck 8; pose height print 3.56 (target 3.2); prone 1.0 target / 1.20 pose, speed 6; stand 5.0 | `C` cycles stand -> crouch -> prone -> stand; full body, nameplate out of frame |

**Exact five frames** in `captures/movement-r6/round-20`:

| frame | what it shows |
| --- | --- |
| `f01-walk-final.jpg` | final walk frame, full body, nameplate out of frame |
| `f02-sprint-final.jpg` | final sprint frame, full body, nameplate out of frame |
| `f03-strafe-final.jpg` | final strafe frame, full body, nameplate out of frame |
| `f04-back-final.jpg` | final back frame, full body, nameplate out of frame |
| `f05-crouch-final.jpg` | final crouch frame, full body, nameplate out of frame |

Result rule: PASS when all five modes are checked with numbers recorded, the open faults are
closed or recorded honestly, both sprint lean reads are recorded, locked speeds 18 and 26 are
unchanged, and all five frames are saved. Record every measured value on fail.

## 5. Final check at the end of the pass

1. All five proof folders exist: `captures/movement-r6/round-16` to
   `captures/movement-r6/round-20`, each with `proof.md`, `proof.json` and its five frames.
2. Every result is `pass`, `fail` or `blocked` honestly. No PASS for a blocked proof. Two
   timeouts stop the proof with `blocked_reason` = `Studio not answering`.
3. Both sprint lean reads are recorded (repo truth 30-35 degrees, measured 31.6 mean / 32 peak;
   handoff second read 18-20 degrees). Locked speeds 18 and 26 are unchanged.
4. Post one `BOARD-BUFFY.md` heading for the pass with the commit, clip names, frame names and
   folder paths. Mark only what the frames and reads show.
5. No game source edit, no save, no publish, no `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked work,
   `RusticShapes.luau` or Movement Audit Pass 1 file touched by this repo desk.
