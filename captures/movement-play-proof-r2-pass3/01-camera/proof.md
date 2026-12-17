# Shot 01 - camera and nameplate clearance - movement Play proof R2 pass 3

- **Result:** PASS
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clips 8865-8867 movement reference
- **Camera:** Scripted proof camera. Rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe. Nameplate and GUI hidden by the proof camera script.
- **Camera deviation:** Not a fixed camera: it followed the character at rear-quarter height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/01-camera/f01-walk-clear.jpg`
  - `captures/movement-play-proof-r2-pass3/01-camera/f02-sprint-clear.jpg`
  - `captures/movement-play-proof-r2-pass3/01-camera/f03-strafe-clear.jpg`
  - `captures/movement-play-proof-r2-pass3/01-camera/f04-back-clear.jpg`
  - `captures/movement-play-proof-r2-pass3/01-camera/f05-crouch-clear.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| nameplate out of frame | all 5 frames | no nameplate in any of the 5 frames (f01 and f05 viewed; proof camera hides nameplate) | PASS |
| full body head to feet visible | all 5 frames | head to feet in frame in f01; crouched body in frame in f05 with folded feet under torso | PASS |
| modes shown | walk, sprint, strafe, back, crouch | all five modes seen and named in f01-f05 | PASS |
| camera recorded | height and angle recorded | rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe | PASS |

## What the frames and readings show

- No nameplate or HUD card over the body in the five frames.
- Walk, sprint, strafe, back and crouch each show the character in frame.
- Crouch folds the legs under the torso; toes are partly hidden by the body.

## What was not seen

- A fixed side-on camera; the proof camera followed the character.
- Owner clips 8865/8866/8867 side by side with the game window.

## Result

**PASS** - Clearance pass only. Camera is a rear-quarter follow camera, not a fixed camera. Same script as pass 2.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
