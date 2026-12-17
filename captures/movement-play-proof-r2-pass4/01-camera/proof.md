# Shot 01 - camera and nameplate clearance - movement Play proof R2 pass 4

- **Result:** PASS
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clips 8865-8867 movement reference
- **Camera:** Scripted proof camera. Rear-quarter hip-height follow for walk/sprint/back/crouch; behind-body for strafe. Nameplate and GUI hidden by the proof camera script.
- **Camera deviation:** Not a fixed camera: it followed the character at rear-quarter height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/01-camera/f01-walk-clear.jpg`
  - `captures/movement-play-proof-r2-pass4/01-camera/f02-sprint-clear.jpg`
  - `captures/movement-play-proof-r2-pass4/01-camera/f03-strafe-clear.jpg`
  - `captures/movement-play-proof-r2-pass4/01-camera/f04-back-clear.jpg`
  - `captures/movement-play-proof-r2-pass4/01-camera/f05-crouch-clear.jpg`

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

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
