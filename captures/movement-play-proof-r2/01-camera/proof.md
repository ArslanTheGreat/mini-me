# Shot 01 - camera and nameplate clearance - movement Play proof R2

- **Result:** PASS
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clips 8865-8867 movement reference
- **Camera:** Scripted proof camera. Rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe. Nameplate and GUI hidden by the proof camera script.
- **Camera deviation:** Not a fixed camera: it followed the character at rear-quarter height. Still no nameplate and the body stays in frame.
- **Frames:**
  - `captures/movement-play-proof-r2/01-camera/f01-walk-clear.jpg`
  - `captures/movement-play-proof-r2/01-camera/f02-sprint-clear.jpg`
  - `captures/movement-play-proof-r2/01-camera/f03-strafe-clear.jpg`
  - `captures/movement-play-proof-r2/01-camera/f04-back-clear.jpg`
  - `captures/movement-play-proof-r2/01-camera/f05-crouch-clear.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| nameplate out of frame | all 5 frames | no nameplate in any of the 5 frames | PASS |
| full body head to feet visible | all 5 frames | head to feet in frame in f01-f04; crouched body in frame in f05 with folded feet partly under torso | PASS |

## What the frames and readings show

- No nameplate or HUD card over the body in any of the five frames.
- Walk, sprint, strafe, back and crouch each show the full character in frame.
- Crouch folds the legs under the torso; toes are partly hidden by the body.

## What was not seen

- A fixed side-on camera; the proof camera followed the character.
- Owner clips 8865/8866/8867 side by side with the game window in this automated pass.

## Result

**PASS** - Clearance pass only. Camera is a rear-quarter follow camera, not a fixed camera.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
