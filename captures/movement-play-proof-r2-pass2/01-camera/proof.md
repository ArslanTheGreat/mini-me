# Shot 01 - camera and nameplate clearance - movement Play proof R2 pass 2

- **Result:** PASS
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clips 8865-8867 movement reference
- **Camera:** Scripted proof camera. Rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe. Nameplate and GUI hidden by the proof camera script.
- **Camera deviation:** Not a fixed camera: it followed the character at rear-quarter height. Still no nameplate and the body stays in frame.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/01-camera/f01-walk-clear.jpg`
  - `captures/movement-play-proof-r2-pass2/01-camera/f02-sprint-clear.jpg`
  - `captures/movement-play-proof-r2-pass2/01-camera/f03-strafe-clear.jpg`
  - `captures/movement-play-proof-r2-pass2/01-camera/f04-back-clear.jpg`
  - `captures/movement-play-proof-r2-pass2/01-camera/f05-crouch-clear.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| nameplate out of frame | all 5 frames | no nameplate in any of the 5 frames | PASS |
| full body head to feet visible | all 5 frames | head to feet in frame in f01-f04; crouched body in frame in f05 with folded feet partly under torso | PASS |
| modes shown | walk, sprint, strafe, back, crouch | all five modes seen and named in f01-f05 | PASS |
| camera recorded | height and angle recorded | rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe | PASS |

## What the frames and readings show

- No nameplate or HUD card over the body in any of the five frames.
- Walk, sprint, strafe, back and crouch each show the full character in frame.
- Crouch folds the legs under the torso; toes are partly hidden by the body.

## What was not seen

- A fixed side-on camera; the proof camera followed the character.
- Owner clips 8865/8866/8867 side by side with the game window in this automated pass.

## Result

**PASS** - Clearance pass only. Camera is a rear-quarter follow camera, not a fixed camera.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
