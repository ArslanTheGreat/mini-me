# MOVEMENT-VFX-BUILD — every state, its numbers, its beat, its feedback, its owner

The build document for the movement refactor. It is written from the owner's governing spec
(`SPEC-movement-vfx.md`), the measured walk study (`STUDY-movement-2026-12-13.md`, read from
`walk-stride.png`, 30 frames at 25 fps), and the numbers already in this repo. **Where this page and the spec
disagree, the spec wins. Where this page and an old doc disagree, this page wins** — it says which old number it
replaces.

**The one conflict, settled once.** `docs/BLENDER-KNOWLEDGE.md` (commit `54a6cb3`) joins the Blender knowledge and
names this page the build truth, with the 25 fps study superseding the walk's elbow and shoulder columns: **the
study's numbers stand here, the older sheet's stay in `plans/CLIP-SPEC-v2.md` as the earlier read, and there is no
third estimate.** Every rule on that page is obeyed here; where it changes this page, it says so in place.

**Two rules from the owner, both binding.**
1. **A pass with no picture is a failed pass.** Every state below is proved by a capture laid beside the clip frame
   or the strip frame it came from, with the angle and the lean written on the picture.
2. **Never publish a place version.** Build, capture, report. The publish is the owner's call, made by hand.

**This is a refactor of a running game.** Nothing here may move a saved field, a DataStore key, an inventory row, a
wallet balance or a pickaxe tier. The one saved field that exists for movement is `profile.deaths`, written by
`Shared/Landing.countDeath` through `Save.save`; no state on this page adds a second one. `Parkour.clear(state)` is
called on death, respawn and leave, so no move survives a respawn.

## How to read a block

Five lines per state, always in this order: **Posture**, **Beat**, **Camera & feedback**, **Blender**, **Roblox**.
Angles are degrees. A number with no tag is either read from the source named beside it or is arithmetic on the
rig's own parts. `[est]` means the build made a choice the clips cannot settle, and the owner can overrule it.
Hip height is the hip line above the planted sole, in studs; the idle is **1.93** (two 0.97-stud leg bones).

**Axis law, for every block.** Torso pitch is on **X** (positive forward), roll on **Z**, yaw on **Y**. The shoulder
swing is on **X only**; a shoulder Z is the fold fault and must be 0 in every state. Hip and knee are on **X only**.
Head angles are on X (chin) and Y (look).

## The flags

Every state carries one flag. Some already exist; the proposed ones all live in one new table,
`Config.MOVEMENT_VFX`, so the owner turns a state off with one edit.

| flag | state it gates | exists today? |
| --- | --- | --- |
| `Parkour.CFG.slide.on` | slide | **yes** |
| `Parkour.CFG.slideJump.on` | slide jump | **yes** |
| `Parkour.CFG.roll.on` | roll | **yes** |
| `Parkour.CFG.vault.on` | vault | **yes** |
| `Parkour.CFG.dash.on` | dash | **yes** |
| `Parkour.CFG.boost.on` | boost | **yes** |
| `Parkour.CFG.wallRun.on` | wall run | **yes** |
| `Landing.CFG.on` | the three landings, fall damage, the flash | **yes** |
| `Config.MOVEMENT_VFX.crouch.on` | crouch, crouch walk | proposed |
| `Config.MOVEMENT_VFX.crawl.on` | crawl | proposed |
| `Config.MOVEMENT_VFX.sprintBeat.on` | sprint start and stop | proposed |
| `Config.MOVEMENT_VFX.hitReact.on` | hit reaction | proposed |
| `Config.MOVEMENT_VFX.death.on` | death screen and respawn sigil | proposed |
| `Config.MOVEMENT_VFX.afterimage.on` | afterimages, streaks, foot dust | proposed |
| `Config.MOVEMENT_VFX.camera.on` | FOV shifts, tilt, impulse | proposed |

Locomotion, the eight directions and the sprint loop already run; they have no on/off flag and do not need one.
Theirs is the one behaviour change: the shoulder moves to X, the elbow to the STUDY's numbers, and the Z roll goes
to 0.

**Two rules from `docs/BLENDER-KNOWLEDGE.md` that change how this page is built.**

- **The lean cannot be written by script on this rig.** The `AnimationConstraint` joints refuse the write and
  `IKControl` on the torso moved the head 0.019 studs. So every lean on this page is carried **by the uploaded
  animation**, and `MovePose` keeps only the facing, the bank and the waist. A pass that adds a lean to `MovePose`
  is a failed pass, whatever the picture shows.
- **The 20-frame walk replaces the stock walk clip.** `LocomotionSet` still owns the state, the rate and the five
  slots; the walk and run slots get the new assets. No second animation system is added.
- **The walk lean is a target, not a code edit.** The code holds **0°** at the walk and `scripts/test/test_move_pose.py`
  pins it; the 3° on this page arrives with the uploaded clip. Changing `MovePose.LEAN.walk` alone would pass no picture
  and break a test.

---

## Part A — the one stride every grounded state starts from

**These numbers come from `walk-stride.png` and the STUDY, not from the old estimate.** The STUDY read: the body
near vertical at **3-5°**, the shoulder swinging **±18°** for a walk and **±32°** for a run, the elbow **almost
straight (10-20°)** at a walk and **80-90°** at a run, the arms opposing the legs one to one, the torso twisting
**not at all** at a walk, the knee lift **small** at a walk and **high** at a run, and the head **not bobbing**.

**Three faults this replaces, with the number that fixes each.**

1. **The arms swing backward, then cross the chest.** The sign is inverted and the rotation is on Z.
   **Fix: shoulder X, positive forward, left and right opposite in sign, Z = 0.**
2. **The swing is too big and the torso bends at the waist.** **Fix: ±18° at the walk, ±32° at the sprint, and one
   lean number — 3° at the walk, 8° at the sprint — with the chest at 0.**
3. **The knees cross inward.** **Fix: hip and knee on X only, the knee peak 64° at the walk, and the two shins
   parallel in every frame.**

### A0. The disputed numbers, settled

One row per number. No third estimate.

| number | the 25 fps study (`STUDY-movement-2026-12-13.md`, from `walk-stride.png`) | the older 30 fps strip (`a-8865-stride.png`, read in `CLIP-SPEC-v2` section 1) | this build page | **kept** |
| --- | --- | --- | --- | --- |
| walk elbow bend | **10-20°**, read as "almost straight" | 78-84° | 15° (table A1) | **the study: 15°** |
| walk shoulder swing | **±18°** | ±20° | ±18° (table A1) | **the study: ±18°** |
| sprint shoulder swing | **±32°** | ±28° | ±32° (table A2) | **the study: ±32°** |

The study wins for all three: it is a 25 fps close-up of the arm and the lean from the same walk, cropped and
enlarged for exactly this question, and the 30 fps strip was read for the leg phase, not the arm. `docs/BLENDER-KNOWLEDGE.md`
says the same, and `CLIP-SPEC-v2.md` carries the note that its two columns are superseded.

### A0b. The three strips the owner watched: idle, walk, sprint

**These strips are not cut, and the page says so rather than pretending.** The source files `8865.mp4` and
`8866 (3).mp4` are **not in this repo and not on disk** — the owner's clips have only ever reached this chat as
pictures, so there is nothing here to cut frames from. The three files below are the answer the moment the mp4s are
saved to `captures/ref/`; the cut is one command each and takes seconds.

| state | strip file | source | seconds | frames at 25 fps | what it shows |
| --- | --- | --- | --- | --- | --- |
| idle | `captures/ref/idle-loop-strip.png` | `8865.mp4` | 0.90-1.90 | 25 | one second of standing, after the title card |
| walk | `captures/ref/walk-stride-strip.png` | `8865.mp4` | 2.80-4.00 | 30 | one full stride, arms and lean |
| sprint | `captures/ref/sprint-stride-strip.png` | `8866 (3).mp4` | 4.30-5.30 | 25 | one stride at speed, the lean, the dust |

```
ffmpeg -ss 2.80 -to 4.00 -i "captures/ref/8865.mp4" -vf fps=25 "captures/ref/walk/f%02d.png"
ffmpeg -i "captures/ref/walk/f%02d.png" -filter_complex tile=6x5 "captures/ref/walk-stride-strip.png"
```

A strip is 6 across and N down, one frame per cell, reading order left to right then down — the same shape as every
other sheet on this job. The walk's range is the STUDY's own (2.80-4.00 s). The sprint's 4.30-5.30 s sits inside the
window where `b-8866` shows the sprint (4.35-8.69 s, the lean read). The exact first and last frame of "one stride"
is set on the first look, because a sprint stride at 26 studs/s is about 9 frames and a 25-frame window holds more
than one.

### A1. Walk 18 — 20 rows, 30 fps, source `walk-stride.png`

Row 0 is the left heel strike, row 10 the right. Rows 0-9 the left leg leads, 10-19 the right. Play at **Animator
speed 3.00** for walk 18.

| row | lead | L hip | L knee | R hip | R knee | L shoulder X | R shoulder X | elbow | hip h | lean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | L plant | +30 | 8 | −30 | 26 | −18 | +18 | 15 | 1.74 | 3 |
| 1 | L | +27 | 11 | −27 | 36 | −17 | +17 | 15 | 1.80 | 3 |
| 2 | L | +19 | 14 | −19 | 54 | −15 | +15 | 15 | 1.88 | 3 |
| 3 | L | +11 | 16 | −11 | 64 | −11 | +11 | 15 | 1.92 | 3 |
| 4 | L | +3 | 20 | −3 | 58 | −6 | +6 | 15 | 1.90 | 3 |
| 5 | L | +0 | 22 | +0 | 48 | 0 | 0 | 15 | 1.87 | 3 |
| 6 | L | −3 | 20 | +3 | 42 | +6 | −6 | 15 | 1.86 | 3 |
| 7 | L | −11 | 18 | +11 | 35 | +11 | −11 | 15 | 1.84 | 3 |
| 8 | L | −19 | 16 | +19 | 21 | +15 | −15 | 15 | 1.89 | 3 |
| 9 | L | −27 | 21 | +27 | 14 | +17 | −17 | 15 | 1.81 | 3 |
| **10** | **R plant** | **−30** | **26** | **+30** | **8** | **+18** | **−18** | **15** | **1.74** | **3** |
| 11 | R | −27 | 36 | +27 | 11 | +17 | −17 | 15 | 1.80 | 3 |
| 12 | R | −19 | 54 | +19 | 14 | +15 | −15 | 15 | 1.88 | 3 |
| 13 | R | −11 | 64 | +11 | 16 | +11 | −11 | 15 | 1.92 | 3 |
| 14 | R | −3 | 58 | +3 | 20 | +6 | −6 | 15 | 1.90 | 3 |
| 15 | R | +0 | 48 | +0 | 22 | 0 | 0 | 15 | 1.87 | 3 |
| 16 | R | +3 | 42 | −3 | 20 | −6 | +6 | 15 | 1.86 | 3 |
| 17 | R | +11 | 35 | −11 | 18 | −11 | +11 | 15 | 1.84 | 3 |
| 18 | R | +19 | 21 | −19 | 16 | −15 | +15 | 15 | 1.89 | 3 |
| 19 | R | +27 | 14 | −27 | 21 | −17 | +17 | 15 | 1.81 | 3 |

**These replace the elbow 78-84 and the shoulder ±20 in `plans/CLIP-SPEC-v2.md`.** The STUDY is a 25 fps close-up
of the same walk and it is the better read: **the walk's elbow is 15°, almost straight.** Hip, knee and hip height
are unchanged, because the step split is the measured 2.0 studs.

### A2. Sprint 26 — 20 rows, 30 fps

Same rows, the stride opened to 2.4 studs (±37°), the arm at ±32°, the elbow at 85°, and the lean at 8°. Play at
**Animator speed 3.60**.

| row | lead | L hip | L knee | R hip | R knee | L shoulder X | R shoulder X | elbow | hip h | lean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | L plant | +37 | 12 | −37 | 55 | −32 | +32 | 85 | 1.65 | 8 |
| 1 | L | +33 | 16 | −33 | 66 | −30 | +30 | 85 | 1.74 | 8 |
| 2 | L | +24 | 20 | −24 | 78 | −26 | +26 | 85 | 1.85 | 8 |
| 3 | L | +13 | 22 | −13 | 73 | −19 | +19 | 85 | 1.90 | 8 |
| 4 | L | +4 | 26 | −4 | 63 | −10 | +10 | 85 | 1.87 | 8 |
| 5 | L | +0 | 28 | +0 | 53 | 0 | 0 | 85 | 1.83 | 8 |
| 6 | L | −4 | 27 | +4 | 48 | +10 | −10 | 85 | 1.80 | 8 |
| 7 | L | −13 | 25 | +13 | 40 | +19 | −19 | 85 | 1.81 | 8 |
| 8 | L | −24 | 24 | +24 | 26 | +26 | −26 | 85 | 1.86 | 8 |
| 9 | L | −33 | 40 | +33 | 18 | +30 | −30 | 85 | 1.75 | 8 |
| **10** | **R plant** | **−37** | **55** | **+37** | **12** | **+32** | **−32** | **85** | **1.65** | **8** |
| 11 | R | −33 | 66 | +33 | 16 | +30 | −30 | 85 | 1.74 | 8 |
| 12 | R | −24 | 78 | +24 | 20 | +26 | −26 | 85 | 1.85 | 8 |
| 13 | R | −13 | 73 | +13 | 22 | +19 | −19 | 85 | 1.90 | 8 |
| 14 | R | −4 | 63 | +4 | 26 | +10 | −10 | 85 | 1.87 | 8 |
| 15 | R | +0 | 53 | +0 | 28 | 0 | 0 | 85 | 1.83 | 8 |
| 16 | R | +4 | 48 | −4 | 27 | −10 | +10 | 85 | 1.80 | 8 |
| 17 | R | +13 | 40 | −13 | 25 | −19 | +19 | 85 | 1.81 | 8 |
| 18 | R | +24 | 26 | −24 | 24 | −26 | +26 | 85 | 1.86 | 8 |
| 19 | R | +33 | 18 | −33 | 40 | −30 | +30 | 85 | 1.75 | 8 |

### A3. The direction modifiers, on top of A1

| direction | body yaw | torso roll | waist yaw | stride scale | shoulder scale | source |
| --- | --- | --- | --- | --- | --- | --- |
| forward | 0° | 0° | 0° | 1.00 | 1.00 | `walk-stride.png` |
| forwardLeft | +45° | +4° | +6° | 0.95 | 1.00 | `a-8865` `f5`-`f8`, yaw ±12° |
| left | +90° | +8° | +10° | 0.85 | 0.45 | `a-8865` `f11`-`f12`, yaw ±10°; shoulder scale `[est]` |
| backLeft | +135° | +4° | +6° | 0.80 | 0.60 | `[est]`, midpoint |
| back | 180° | 0° | 0° | 0.75 | 0.55 | `a-8865` `f15`-`f16` |
| backRight | −135° | −4° | −6° | 0.80 | 0.60 | `[est]`, midpoint |
| right | −90° | −8° | −10° | 0.85 | 0.45 | mirrored |
| forwardRight | −45° | −4° | −6° | 0.95 | 1.00 | mirrored |

The shoulder scale is how much of the ±18° swing a direction keeps: a strafe takes 45% (the arms stay near the
sides, as the clip shows), a backpedal 55%. **The roll and the waist in this table are ours, not the clip's** — the
clip stays upright in a strafe — but the owner's spec asks for a bank, so they stay and are marked.

---

## Part B — the state blocks

### 1. Idle
- **Picture.** `captures/ref/idle-loop-strip.png` — **not cut yet**: `8865.mp4` is missing from `captures/ref/`. The
  strip is 25 frames at 25 fps (0.90-1.90 s) and it goes here, above the numbers, before this block is called done.
- **Posture.** Torso 0 / 0 / 0. Hip 1.93. Shoulders 0 / 0 on X, elbow 12, hips 0 / 0, knees 0 / 0, head 0. Source:
  STUDY "the body stays upright", the idle frame of `walk-stride.png`.
- **Beat.** From any locomotion: 6 frames (0.20 s) to 90%, started when speed stays under 0.6 studs/s for 2 frames.
  From a landing: the landing's own settle, then 6 frames. No overshoot: the idle must not read as a stance.
- **Camera & feedback.** FOV 70.0. No tilt, no impulse, no dust. Nothing on screen but the character.
- **Blender.** Pose `hg-idle` (already exists, 60 frames). Bones: `LowerTorso`, `UpperTorso`, `Head`, four arm bones,
  four leg bones. Static root; the pelvis is the only mover. Export as a 60-frame `KeyframeSequence` at 30 fps through
  `tools/pose_to_rbxmx.py`; loops.
- **Roblox.** Owner `client/Locomotion` with `Shared/LocomotionSet`, track id `656117400`, rate 1.0, priority Idle.
  Flag: none, always on.

### 2. Forward walk (18 studs/s)
- **Picture.** `captures/ref/walk-stride-strip.png` — **not cut yet**: `8865.mp4` is missing from `captures/ref/`. The
  strip is 30 frames at 25 fps (2.80-4.00 s), one stride, and it goes here above the numbers.
- **Posture.** Torso 3 / 0 / 0. Hip 1.74 at the plants, 1.92 at mid-stance. Shoulders ±18 on X, elbow 15, hips ±30,
  knees 8-64, head 0. Source: `walk-stride.png` (STUDY), table A1, 20 rows.
- **Beat.** Idle to walk 4 frames (0.133 s) at speed 1.5; walk to run 5 frames at 18; the legs are the clip's, the
  torso is the ease. Signal: the humanoid's own `Running` state plus a real speed over 1.5.
- **Camera & feedback.** FOV 70, no tilt. No dust at a walk — the clip's feet are quiet and the STUDY says so.
- **Blender.** Pose `hg-walk-20` (new; `hg-walk` is 24 frames and re-keys). Bones: `LowerTorso`, `UpperTorso`,
  `Head`, both shoulders, both elbows, both hips, both knees, both feet. Root static; the pelvis carries the bob
  (z −0.19 at the plants, 0 at mid-stance). Export 20 frames at 30 fps, looped.
- **Roblox.** Owner `client/Locomotion` + `Shared/MovePose` (lean and facing). The walk track is the new asset, and
  `LocomotionSet.RATE.walk` becomes the ratio of the new clip's ground speed to 18, measured the same way pass 154
  measured 4.67. Flag: none; `MovePose.EASE` sets the blend times.

### 3. Forward-left diagonal walk
- **Posture.** Torso 3 / +4 / +45 body yaw, waist +6. Hip 1.74-1.92. Shoulders ±18 (scale 1.00), elbow 15, hips ±30,
  knees 8-64, head 0 on X and −6 on Y (the eyes lead the turn). Source: A1 + A3 row `forwardLeft`.
- **Beat.** 5 frames (0.167 s) from forward, started when the input direction changes by 22.5° or more; the facing
  eases over 0.18 s (5.4 frames), the angles over 0.10 s (3 frames), as `MovePose.EASE` already does.
- **Camera & feedback.** FOV 70. A 2° camera roll into the turn for 0.20 s `[est]`, then back.
- **Blender.** Same 20-frame stride with the pelvis yawed 45°, the bank on `LowerTorso`, the waist on `UpperTorso`.
  Root static.
- **Roblox.** Owner `Shared/MovePose` + `client/MovePoseRunner`, row `forwardLeft`. Flag: none.

### 4. Forward-right diagonal walk
- **Posture.** Torso 3 / −4 / −45 body yaw, waist −6. Hip 1.74-1.92. Shoulders ±18 (scale 1.00), elbow 15, hips ±30,
  knees 8-64, head 0 on X and +6 on Y. Source: A3 row `forwardRight`, mirrored from `forwardLeft`.
- **Beat.** 5 frames (0.167 s) from forward, started when the input direction changes by 22.5° or more; facing over
  0.18 s, angles over 0.10 s.
- **Camera & feedback.** FOV 70. A −2° camera roll into the turn for 0.20 s `[est]`, then back.
- **Blender.** The 20-frame stride with the pelvis yawed −45°, the bank on `LowerTorso`, the waist on `UpperTorso`.
  Root static.
- **Roblox.** `Shared/MovePose` row `forwardRight` + `client/MovePoseRunner`. Flag: none.

### 5. Left strafe
- **Posture.** Torso 3 / +8 / +90, waist +10. Hip 1.78-1.92 (a strafe step is shorter). Shoulders ±8 on X **only**
  (scale 0.45), elbow 15, hips ±26, knees 8-56, head 0. Source: A3 row `left`; the small shoulder swing is
  `[est]` from the clip's hands staying at the sides.
- **Beat.** 5 frames from forward; 6 frames back to forward. Signal: input direction across the body.
- **Camera & feedback.** FOV 70, no roll. **No shoulder Z** — the old table opened the arms 12° here, and that was
  the fold.
- **Blender.** The 20-frame stride with the pelvis at 90°, the legs cross-stepping, the arms near the sides.
- **Roblox.** `MovePose` row `left`, `MovePoseRunner`. Flag: none.

### 6. Right strafe
- **Posture.** Torso 3 / −8 / −90, waist −10. Hip 1.78-1.92. Shoulders ±8 on X **only** (scale 0.45), elbow 15,
  hips ±26, knees 8-56, head 0. Source: A3 row `right`, mirrored from `left`.
- **Beat.** 5 frames from forward; 6 frames back. Signal: input direction across the body.
- **Camera & feedback.** FOV 70, no roll. **No shoulder Z** — a Z roll here is the fold fault.
- **Blender.** The 20-frame stride with the pelvis at −90°, the legs cross-stepping, the arms near the sides.
- **Roblox.** `MovePose` row `right`, `MovePoseRunner`. Flag: none.

### 7. Back-left diagonal
- **Posture.** Torso 3 / +4 / +135, waist +6. Hip 1.76-1.90. Shoulders ±11 (scale 0.60), elbow 15, hips ±24,
  knees 8-50, head Y −8. Source: A3 row `backLeft`; the shoulder scale is `[est]`.
- **Beat.** 6 frames from forward, 6 back. Signal: input 135° off the facing.
- **Camera & feedback.** FOV 70, a 2° roll for 0.20 s `[est]`.
- **Blender.** 20-frame stride, pelvis at 135°.
- **Roblox.** `MovePose` row `backLeft`. Flag: none.

### 8. Back-right diagonal
- **Posture.** Torso 3 / −4 / −135, waist −6. Hip 1.76-1.90. Shoulders ±11 (scale 0.60), elbow 15, hips ±24,
  knees 8-50, head Y +8. Source: A3 row `backRight`, mirrored from `backLeft`.
- **Beat.** 6 frames from forward, 6 back. Signal: input 135° off the facing.
- **Camera & feedback.** FOV 70; a −2° roll for 0.20 s `[est]`.
- **Blender.** The 20-frame stride with the pelvis at −135°.
- **Roblox.** `MovePose` row `backRight`. Flag: none.

### 9. Backpedal (180°)
- **Posture.** Torso −4 / 0 / 180 (a small lean back, because the body walks away from its facing). Hip 1.76-1.90.
  Shoulders ±10 (scale 0.55), elbow 18, hips ±22, knees 8-44, head 0 on X, Y 0. Source: A3 row `back`; the −4 lean
  is `[est]`.
- **Beat.** 6 frames from forward; the facing turns 180° over 0.18 s the short way, never through the side.
- **Camera & feedback.** FOV 70, no roll.
- **Blender.** 20-frame stride reversed, pelvis 180°, the head kept level.
- **Roblox.** `MovePose` row `back`; the `shortest` seam already handles 180°. Flag: none.

### 10. Sprint start
- **Posture.** Lean 3° at frame 0 to 12° at frame 9, then back to 8° by frame 16 (the beat, not a permanent angle).
  Hip 1.74 at the first plant, shoulders ramping 18 → 32, elbow 85, hips ±20 at the first step then ±30, head 0
  (the head stays level because the chest does not bend). Source: lean, `b-8866` `f5`-`f9` (12° hips + 4° chest,
  read at a sprint start); the 8° steady value comes from the STUDY's 8-12°.
- **Beat.** 9 frames (0.30 s) from the walk stride, started when sprint is pressed with speed over 18; the first
  stride shortens to ±20° so the body accelerates into the stride.
- **Camera & feedback.** FOV 70 → 74 over 8 frames; one impulse of 0.05 studs at frame 1, 0.12 s. **Foot dust: 3
  puffs at each foot, 0.35 s life, 0.5 stud rise, 2.0 stud spread.** The clip's own bullet says "foot dust particles"
  and "ground reaction effect".
- **Blender.** Pose `hg-sprint-start` (new, 16 frames): pelvis drops 0.10 and pitches 3 → 12; feet push back.
  Export a 16-frame non-looping sequence at 30 fps.
- **Roblox.** New module `client/SprintBeat`; flag `Config.MOVEMENT_VFX.sprintBeat.on`. It plays the start asset,
  then hands to the sprint loop at frame 16.

### 11. Sprint loop (26 studs/s)
- **Picture.** `captures/ref/sprint-stride-strip.png` — **not cut yet**: `8866 (3).mp4` is missing from `captures/ref/`.
  The strip is 25 frames at 25 fps (4.30-5.30 s), one stride, and it goes here above the numbers.
- **Posture.** Torso 8 / 0 / 0. Hip 1.65 at the plants, 1.90 at mid-stance. Shoulders ±32 on X, elbow 85, hips ±37,
  knees 12-78, head 0. Source: STUDY (shoulder ±32, elbow 80-90, lean 8-12) and table A2. Play at rate 3.60.
- **Beat.** 5 frames from the walk stride; nothing loops inside the state — the clip is the loop.
- **Camera & feedback.** FOV 74 held. **Two dust puffs per plant, 0.30 s life.** No streaks, no vignette, no
  afterimages at a sprint; the clip shows dust only.
- **Blender.** `hg-sprint-20`: the A2 table, pelvis bob 0.25 studs, root static. Export 20 frames at 30 fps, looped.
- **Roblox.** `client/Locomotion` + `Shared/LocomotionSet` run track, `RATE.run` = measured ratio; `MovePose` adds
  nothing while sprinting except the 8° lean. Flag: none.

### 12. Sprint stop
- **Posture.** Lean 8 → 0 over 7 frames; hip dips 1.74 → 1.55 for 5 frames and returns; both knees 30, feet slide
  forward to hips ±20; shoulders fall to ±10; head 0. Source: the skid is `[est]`; `b-8866` shows the stop, not its
  frames.
- **Beat.** 7 frames (0.233 s) on release, then 4 frames to the walk or the idle. Signal: sprint released, speed
  over 12. A "skid recovery" of 6 frames follows, where the feet are ahead of the hips and the body catches up.
- **Camera & feedback.** FOV 74 → 70 over 10 frames; impulse 0.10 studs, 0.16 s. **6 puffs, 0.35 s**, one skid line
  on the ground for 0.25 s.
- **Blender.** `hg-sprint-stop` (new, 14 frames): pelvis drops 0.19 and pitches back to 0; the feet lead.
  Non-looping.
- **Roblox.** New module `client/SprintBeat` (same owner as the start); flag `Config.MOVEMENT_VFX.sprintBeat.on`.

### 13. Crouch (idle)
- **Posture.** Torso 8 / 0 / 0. Hip **1.30** (a 0.63 drop). Shoulders 8 forward, elbow 30, hips 62, knees 78, head
  −4. Source: `[est]`, built from the spec's words "hips lowering smoothly, knees bent, torso pitched forward
  slightly"; hips 68° and knees 84° put the hip at exactly 1.30 on the 2.0-stud leg
  (`0.97·cos 68 + 0.97·cos 16 = 1.30`).
- **Beat.** 8 frames (0.267 s) from the walk or the idle, started by the crouch key. Exit is 6 frames. The hip
  height eases on the same 0.267 s curve, so the body lowers rather than drops.
- **Camera & feedback.** FOV 70 → 66 over 0.20 s, camera height −0.35 studs over the same time. No dust.
- **Blender.** Pose   `hg-crouch-idle` (new, 30 frames): pelvis z −0.63, both knees 84, both hips 68, torso 8.
  Looped.
- **Roblox.** **New module** `client/Crouch`; flag `Config.MOVEMENT_VFX.crouch.on`. It also lowers the humanoid's
  `HipHeight` by the same 0.63 so the feet stay on the floor.

### 14. Crouch walk
- **Posture.** Torso 8 / 0 / 0. Hip 1.25. Shoulders ±10, elbow 30, hips ±16 around the 70° crouch, knees 88-96,
  head −4. Speed 8 studs/s. Source: `[est]`, the crouch posture with a short stride; hips 70 / knees 88 gives
  1.25.
- **Beat.** 4 frames from the crouch idle; 5 frames back. Signal: movement over 1.5 while crouched.
- **Camera & feedback.** FOV 66 held; camera height −0.35 held. No dust.
- **Blender.** `hg-crouch-walk` (new, 24 frames at 30 fps): the crouch base plus a ±16° hip swing. Looped.
- **Roblox.** `client/Crouch`, same flag; it plays the walk track through an `AnimationTrack` at a measured rate.

### 15. Crawl
- **Posture.** Torso 14 / 0 / 0. Hip **0.55**. Shoulders alternate −55 / +15 on X (the arms reach forward and pull),
  elbows 45, hips 68, knees 100, head −8. Speed 6 studs/s. Source: `[est]`, from the spec's "chest, hips and limbs
  close to the floor, alternating arm, leg and hip crawl motion". **The knee is the ground contact here**, not the
  foot, so the hip height is the thigh's projection plus the knee's 0.20 radius: `0.97·cos 68 + 0.20 = 0.56`.
- **Beat.** 10 frames (0.333 s) from the crouch; 8 frames back. Signal: crouch held and forward pressed.
- **Camera & feedback.** FOV 66 → 72 (the camera drops and looks ahead); camera height −1.05; no dust.
- **Blender.**   `hg-crawl` (new, 40 frames): pelvis z −1.38, the chest 14° down, the arms and the opposite legs
  alternating. Looped.
- **Roblox.** **New module** `client/Crawl`; flag `Config.MOVEMENT_VFX.crawl.on`.

### 16. Slide
- **Posture.** Torso **−18** (leaning back, feet forward). Hip **0.65**. Shoulders −25 both (arms back), elbow 20,
  hips 40, knees 95, head 0. Source: the posture is `[est]` from the spec's "feet-forward tucked slide posture";
  the timing is measured: **0.85 s, 25.5 frames** (`Parkour.CFG.slide.time`). **The feet are ahead of the hips and
  the seat is 0.65 above the floor**, so the plant formula does not apply; `Parkour.CFG.slide.height` 2.0 is the
  humanoid offset that gets the hip there.
- **Beat.** 4 frames into the tuck (0.133 s), started by sprint plus a press at speed ≥24 (`Parkour` already gates
  it); 25.5 frames of slide; 5 frames out to the run or the stand.
- **Camera & feedback.** FOV 70 → 76 over 5 frames, a **6° roll** toward the travel for 0.20 s `[est]`. **Streaks:
  6 lines, 0.30 s. Dust: 10 puffs at the entry, 0.35 s.** Afterimages every 0.08 s while sliding (4 copies).
- **Blender.**   `hg-slide` (new, 26 frames): pelvis drops to 0.65 and pitches −18; the root does **not** move — the
  slide's travel is the humanoid's, not the clip's. Non-looping.
- **Roblox.** Rules: `Shared/Parkour` (`Parkour.CFG.slide.on`). Pose and feedback: **new module** `client/ParkourPose`;
  flag `Parkour.CFG.slide.on` gates both.

### 17. Slide jump
- **Posture.** Torso 6 / 0 / 0. Hip 1.93 at the launch, 1.80 at the apex of the pose. Shoulders +40 both (arms up),
  elbow 20, hips 0, knees 20, head 0. Source: `[est]`; the lift is measured, **`Parkour.CFG.slideJump.up = 34`**.
- **Beat.** 3 frames from the slide to the launch (0.10 s), then the airborne pose for 0.25 s, then the fall. Signal:
  jump pressed while sliding — `Parkour` already allows it.
- **Camera & feedback.** FOV 76 → 74; one dust burst of 4 puffs at the launch, 0.30 s. No afterimages.
- **Blender.** `hg-slide-jump` (new, 10 frames): the legs extend, the arms rise. Non-looping.
- **Roblox.** Rules `Parkour.CFG.slideJump.on`; pose `client/ParkourPose`.
- Note: the state keeps the slide's speed, 30 falling to 26, so the launch never dead-stops.

### 18. Roll
- **Posture.** A full somersault: chest 35, hips 110, knees 120, arms 60 in, head 20 tucked. Hip height passes
  through 0.55 at the deepest. Source: `[est]`; the timing is measured, **0.55 s = 16.5 frames**
  (`Parkour.CFG.roll.time`).
- **Beat.** 2 frames into the tuck, 16.5 frames of rotation, 4 frames out. Signal: dive pressed at speed ≥20, or a
  landing over 40 studs/s — `Parkour` gates both.
- **Camera & feedback.** FOV 70 → 73. **The camera does not roll**; the character's somersault is the only rotation,
  or the screen makes people sick. Dust 4 puffs at the exit, 0.30 s; 2 afterimages.
- **Blender.** `hg-roll` (new, 17 frames): **the rotation is on the pelvis**, 0 → 360° about X, with the tuck held;
  the root stays put so the humanoid's own motion carries the travel. Non-looping.
- **Roblox.** Rules `Parkour.CFG.roll.on`; pose `client/ParkourPose`.

### 19. Vault
- **Posture.** Torso 25. Hip **3.90 at the apex** (+2.0 over the idle, clearing an obstacle up to 4.0 —
  `Parkour.CFG.vault.rise` is the obstacle limit, not the lift). The right arm plants 70 forward, the left 20 back,
  elbow 10. Hips 60, knees 90, head −6. Source: `[est]`; the reach, clear and time are measured config,
  0.45 s = 13.5 frames.
- **Beat.** 3 frames to the plant, 13.5 frames over, 4 frames down. Signal: an obstacle inside `reach` 5.0, under
  `rise` 4.0, with `clear` 4.5 — `Parkour.canVault` already tests all three.
- **Camera & feedback.** FOV 70 → 72; 3 puffs at the plant, 0.30 s; one hand-print decal for 0.20 s `[est]`.
- **Blender.**   `hg-vault` (new, 14 frames): pelvis rises 2.0 and pitches 25; one hand reaches. Non-looping.
- **Roblox.** Rules `Parkour.CFG.vault.on`; pose `client/ParkourPose`.

### 20. Dash
- **Posture.** Torso 12 (a forward snap). Hip 1.80. Shoulders −30 both (arms trail), elbow 25, hips 30, knees 30,
  head 0. Source: `[est]`; the speed is measured, **60** (`Parkour.CFG.dash.speed`), **0.18 s = 5.4 frames**.
- **Beat.** 1 frame of anticipation is **not** allowed — the dash is instant; 5.4 frames of pose, 4 frames out.
  Signal: dash pressed, uses > 0, cooldown 0 (`Parkour` gates it, 2 uses).
- **Camera & feedback.** FOV 70 → 78 over 3 frames and back over 8; impulse 0.12 studs, 0.12 s. **Afterimages: 4
  copies at 0.04 s spacing, each fading over 0.30 s, transparency 0.55 → 1.** Streaks 4 lines, 0.25 s.
- **Blender.** `hg-dash` (new, 6 frames): a whole-body snap, the arms back. Non-looping.
- **Roblox.** Rules `Parkour.CFG.dash.on`; pose `client/ParkourPose`; the ghosts from a new
  `client/Afterimage` (flag `Config.MOVEMENT_VFX.afterimage.on`).

### 21. Boost
- **Posture.** Torso 14. Hip 1.70. Shoulders ±40, elbow 90, hips ±33, knees 12-70, head 0. Speed 36 top, energy
  drain 0.4/s, refill 0.2/s — all measured `Parkour.CFG.boost`. Source: lean `[est]`, from the spec's "sustained
  high-speed state with forward lean".
- **Beat.** 6 frames in from the sprint; held for as long as the energy lasts; 8 frames out. Signal: boost held with
  energy ≥ 0.25.
- **Camera & feedback.** FOV 76 held; **a streak band around the screen edge, 10 lines, 0.40 s**; afterimages every
  0.10 s while held; no vignette.
- **Blender.** The sprint 20-frame loop at rate 5.0 (the sprint's 3.6 × 36 / 26) with the lean at 14 — no new
  asset, one parameter.
- **Roblox.** Rules `Parkour.CFG.boost.on`; pose `client/ParkourPose`; streaks `client/Afterimage`.

### 22. Wall run
- **Posture.** Torso roll **28° toward the wall**, pitch 6, yaw 0. Hip 1.80. Shoulders 20 / 45 (the wall-side arm
  higher), elbow 70, hips ±35 with the wall-side leg shortened to ±20, knees 15-60, head Y 10 toward the wall.
  Duration **1.1 s = 33 frames**, min speed **22**. Source: roll 28° is `[est]` from `e-8870` `f4`-`f6`, where the
  body is visibly tilted and the streaks run along the wall.
- **Beat.** 4 frames into the tilt from the air pose; 33 frames; 4 frames out to the wall jump or the fall. Signal:
  `input.wall` inside the stick distance 0.9 at speed ≥22 — `Parkour` gates it.
- **Camera & feedback.** FOV 72; **camera roll 8°** toward the wall for the whole run, 4 frames in and 4 out; 8
  streak lines along the wall, 0.30 s.
- **Blender.** `hg-wallrun` (new, 33 frames): pelvis rolled 28°, the legs striding along the wall plane. Looped.
- **Roblox.** Rules `Parkour.CFG.wallRun.on`; pose `client/ParkourPose`.

### 23. Small landing
- **Posture.** Torso 6. Hip **1.83** (a 0.10 dip), knees 35, hips 25, shoulders 10 forward, elbow 20, head −2.
  Source: settle **0.12 s = 3.6 frames**, crouch 0.0 — measured `Landing.CFG`; the angles are `[est]`, and
  hips 25 / knees 35 gives 1.83 on the 2.0-stud leg.
- **Beat.** 3.6 frames from the fall pose; no hold; straight to the idle or the walk.
- **Camera & feedback.** FOV 70; no dip, no dust, no vignette (`Landing.CFG.crouch.small = 0`, `puffs.small = 0`).
- **Blender.** `hg-land-small` (new, 4 frames): knees 35, pelvis −0.10. Non-looping.
- **Roblox.** `Shared/Landing` classifies and applies the crouch; pose `client/ParkourPose`. Flag `Landing.CFG.on`.

### 24. Medium landing
- **Posture.** Torso 12. Hip **1.54** (a 0.39 dip), knees 70, hips 50, shoulders 15 forward, elbow 25, head −4.
  Source: settle **0.28 s = 8.4 frames**, crouch **1.2**, one puff — measured `Landing.CFG`; hips 50 / knees 70
  gives 1.54.
- **Beat.** 8.4 frames from the fall pose, then 4 frames up to the idle or the walk. Signal: speed down 50-86.
- **Camera & feedback.** FOV 70; **1 dust puff, 0.35 s**; camera dip 0 (`Landing.CFG.cameraDip.medium = 0.0`).
- **Blender.** `hg-land-medium` (new, 9 frames): knees 70, pelvis −0.39. Non-looping.
- **Roblox.** `Shared/Landing`; pose `client/ParkourPose`. Flag `Landing.CFG.on`.

### 25. Heavy landing
- **Posture.** Torso 20. Hip **1.22** (a 0.71 dip), knees 96, hips 68, shoulders 25 forward, elbow 30, head −6.
  Source: settle **0.55 s = 16.5 frames**, crouch **3.0**, two puffs, camera dip **0.9** — measured `Landing.CFG`;
  hips 68 / knees 96 gives 1.22.
- **Beat.** 16.5 frames from the fall pose, then 6 frames up. Signal: speed down 87 and over.
- **Camera & feedback.** FOV 70 → 68 for 0.20 s and back; **camera dip 0.9 studs over 0.25 s**; **2 puffs, 0.35 s**;
  **the red vignette, 0.45 s, strength 0.35-1** from the damage. Damage: **5 at the line, +0.5 per stud/s, capped
  60**, never lethal from full health — all `Landing`.
- **Blender.** `hg-land-heavy` (new, 17 frames): knees 96, pelvis −0.71, the chest 20° down. Non-looping.
- **Roblox.** `Shared/Landing` (tier, damage, death count); pose `client/ParkourPose`; the vignette is the flash that
  exists today, and **it must become a full-screen tint** — the clip `d-8868` `f9` shows one and `Landing` refuses it.

### 26. Hit reaction
- **Posture.** Torso **−8** on X (a snap back), roll 0, head +6, shoulders 15 forward, elbows 25, hips 8, knees 12,
  hip 1.92. Source: `[est]`; the spec asks for "hit reactions" and no clip shows one.
- **Beat.** 6 frames (0.20 s) from the current pose, then 8 frames back. Signal: a health drop of 1 or more.
- **Camera & feedback.** FOV −2 for 0.10 s and back; a red flash on the health bar, 0.06 s; the vignette only if the
  drop is over 20.
- **Blender.** `hg-hit` (new, 7 frames): one snap back. Non-looping, additive in feel only — it replaces the pose for
  its length, then returns.
- **Roblox.** **New module** `client/HitReact`; flag `Config.MOVEMENT_VFX.hitReact.on`. It listens to the same
  `HealthChanged` that `Landing.client` already uses.

### 27. Death
- **Posture.** A collapse to the ground: torso 60, hip **0.35**, knees 120, hips 30, arms 20, head 30. The body ends
  lying, chest down. Source: `[est]`; the spec asks for a death screen with a counter, and the counter exists.
- **Beat.** 36 frames (1.2 s) from the last pose to the ground; the screen fade starts at frame 12 and reaches 0.35
  black at frame 36; the death counter ticks once. Signal: `humanoid.Died` — already wired in `Landing.died`.
- **Camera & feedback.** FOV 70 → 66; a 1.0 s fade to 0.35 black with the death count on it; no dust.
- **Blender.** `hg-death` (new, 36 frames): the collapse, pelvis to 0.35. Non-looping, holds the last frame.
- **Roblox.** `Shared/Landing.died` owns the counter and the 4 s timer (`death.respawn = 4.0`); the screen is a **new
  module** `client/DeathScreen`; flag `Config.MOVEMENT_VFX.death.on`. `Parkour.clear(state)` must run here.

### 28. Respawn
- **Posture.**   Rise from the heavy-landing crouch to the idle over 18 frames (0.6 s): torso 20 → 0, hip 1.22 → 1.93,
  knees 96 → 0, arms 15 → 0, head −6 → 0. Source: `[est]`.
- **Beat.** 18 frames up, then 6 frames to the idle. Signal: the respawn timer ends (`Landing` already sets
  `HG_RespawnAt` and `HG_Burst`).
- **Camera & feedback.** FOV 74 → 70 over 18 frames; **one ground sigil, 0.80 s**, and **one shockwave ring, 0.50 s,
  6 studs radius** at the feet; a 0.15 s white flash at frame 1.
- **Blender.** `hg-respawn` (new, 19 frames): the crouch to the stand. Non-looping.
- **Roblox.** **New module** `client/RespawnFx`; flag `Config.MOVEMENT_VFX.death.on` (same gate as the death screen).

---

## Part C — what the spec asks for that the clips cannot show

The build must choose here, and the owner must see the choice on a picture.

| what the spec asks | why no clip settles it | the number this page chose |
| --- | --- | --- |
| crouch, crouch walk, crawl postures | no clip shows a crouch or a crawl at all | hip 1.30 / 0.80, knees 78 / 95 — `[est]` |
| slide, roll, vault, dash, boost, wall run start and end poses | `e-8870` frames are 1.39 s apart and every move is shorter than that | tilt 28°, rise 4.0, tuck 120°, all `[est]` |
| the durations of the landing settles | `d-8868`'s landing frames are 2.03 s apart | from `Landing.CFG`: 0.12 / 0.28 / 0.55 s |
| every FOV number and camera roll | no clip shows a field of view change that can be measured | 70 base, +4 sprint, +8 dash, +10 boost — `[est]` |
| dust counts, streak counts, afterimage spacing | shorter than one sheet frame in every clip | 3-10 puffs, 4-10 lines, 0.04-0.10 s — `[est]` |
| the stamina bar's drain and refill | `b-8866` shows the bar, not its numbers | 0.4/s drain, 0.2/s refill (already in `Parkour`) |
| hit reaction, death screen, respawn sigil | no clip shows any of them | the poses and fades above — `[est]` |
| the QTE prompt and its window | `f-8871-qte` has not been received | **not specified here**; it needs that clip |
| the vault's obstacle heights | the vault frames show one blue block, one figure tall | `rise 4.0`, `reach 5.0` (already in `Parkour`) |

### The QTE state: no block, and it says so

**There is no QTE state block on this page, because there is no QTE clip.** `f-8871-qte` (23.6 s) **does not exist in
this repo and is not on this disk** — it has never been received, only named. Nothing about the prompt, the window, the
input or the fail is written here, and no number is invented for it.

What the missing block is waiting on:

1. **The clip or a 30 fps strip of it**, over the prompt and the window, so the window's length can be counted in
   frames instead of guessed.
2. **Three answers from the owner:** which input opens the prompt, how long the window lasts, and what a miss does
   (nothing, a stumble, or a fall).
3. **A place in the state machine:** this page has no QTE state between the parkour states, and `src` has no module
   for it — a search for `QTE` finds nothing.

Until all three land, the QTE is a named gap and not a state. The other 28 blocks are unaffected.

**One more thing no clip can show:** whether the walk reads right at 3× playback. At Animator speed 3.00 the renderer
shows about 7 of the 20 rows per stride. The only honest proof is the side-by-side capture: the game's walk beside
`walk-stride.png` at the same four moments — contact, mid-stance, toe-off, swing peak.

## Part D — the picture ledger

**Every state on this page is unproved today.** That is the honest count: three blocks name the strip they need and
the strip is not cut, and the other 25 have no picture at all. A state leaves this table only when a picture sits
beside its block.

| state | the picture it needs | where the picture comes from | state today |
| --- | --- | --- | --- |
| idle | `captures/ref/idle-loop-strip.png` | `8865.mp4` 0.90-1.90 s, 25 fps | **strip owed: source missing** |
| forward walk | `captures/ref/walk-stride-strip.png` | `8865.mp4` 2.80-4.00 s, 25 fps | **strip owed: source missing** |
| sprint loop | `captures/ref/sprint-stride-strip.png` | `8866 (3).mp4` 4.30-5.30 s, 25 fps | **strip owed: source missing** |
| forward-left, forward-right, left, right, back-left, back-right, backpedal | one strip per direction from the same walk clip | `8865.mp4`, the direction change beats | no picture |
| sprint start, sprint stop | a strip over the beat | `8866 (3).mp4` 2.0-3.5 s and the stop | no picture |
| crouch, crouch walk, crawl | a recording of the built state | the Studio recorder (plugin not in the repo yet) | no picture, and no clip exists |
| slide, slide jump, roll, vault, dash, boost, wall run | the built state, recorded at 30 fps | Studio recorder; the target move is in `8870 (3).mp4`, 1.39 s apart | no picture |
| small, medium, heavy landing | the built state, recorded | Studio recorder; target in `8868 (3).mp4` section 3 | no picture |
| hit reaction | the built state, recorded | Studio recorder; **no clip shows a hit reaction** | no picture, and no clip exists |
| death, respawn | the built state, recorded | Studio recorder; **no clip shows a death or a respawn** | no picture, and no clip exists |
| QTE | the clip | `f-8871-qte`, **not received** | no block, no picture |

**Read that table as the size of the job left, not as an excuse.** Every state with a clip behind it — idle, walk,
the eight directions, the sprint, the parkour set, the three landings — can be proved the day the owner's mp4s are in
`captures/ref/`. The six with no clip at all — crouch, crouch walk, crawl, hit reaction, death, respawn — can only be
proved against his word, and their blocks say `[est]` because of it.

## The check list before any pass is called done

1. **A picture per state**, laid beside its clip or strip frame, with the angle and the lean written on it.
2. **The three faults measured on the picture:** shoulder sign positive forward, shoulder Z 0, lean 3° / 8°.
3. **The save untouched:** `profile.deaths` the only movement field, `Parkour.clear` on death, no new DataStore key.
4. **No publish.** Build and capture only.
5. **The suite:** `python3 scripts/maintain.py --check`.
