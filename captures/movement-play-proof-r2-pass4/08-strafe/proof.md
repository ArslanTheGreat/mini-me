# Shot 08 - strafes keep the stock clip - movement Play proof R2 pass 4

- **Result:** PASS
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction, strafes)
- **Camera:** Scripted proof camera: behind the body, centered. Nameplate hidden.
- **Camera deviation:** Behind-body strafe proof camera, not a fixed side view.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/08-strafe/f01-strafe-A.jpg`
  - `captures/movement-play-proof-r2-pass4/08-strafe/f02-strafe-D.jpg`
  - `captures/movement-play-proof-r2-pass4/08-strafe/f03-strafe-A-held.jpg`
  - `captures/movement-play-proof-r2-pass4/08-strafe/f04-strafe-D-held.jpg`
  - `captures/movement-play-proof-r2-pass4/08-strafe/f05-stand.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_StrideActive / rows A | false on pure strafe; left row; facing +10 deg side lean | strideActive [0.0]; left 54/54 steady; facing +10.0 deg; speed 18.09; heading mismatch 0 | PASS |
| HG_StrideActive / rows A_held | false on pure strafe; left row; facing +10 deg side lean | strideActive [0.0]; left 32/32 steady; facing +10.0 deg; speed 18.09; heading mismatch 0 | PASS |
| HG_StrideActive / rows D | false on pure strafe; right row; facing -10 deg side lean | strideActive [0.0]; right 53/53 steady; facing -10.0 deg; speed 18.07; heading mismatch 0 | PASS |
| HG_StrideActive / rows D_held | false on pure strafe; right row; facing -10 deg side lean | strideActive [0.0]; right 30/30 steady; facing -10.0 deg; speed 18.04; heading mismatch 0 | PASS |
| lean / bank | lean <=10 deg, bank <=8 deg | poseLean max 3.7 deg; torso roll median +/-5.0 deg; poseBank 0.0 deg | PASS |
| return to stand | clean stop and stand | stand speed 0.00 (n 104); HG_StrideActive [0.0]; pose direction returns forward ({'forward': 15} tail) | PASS |

## What the frames and readings show

- Strafe keeps the stock clip: HG_StrideActive false and feet stay low (sole rise 0.70-0.78 studs).
- Body faces the camera with a 10-degree side lean; it does not turn to travel.
- Clean return to stand in f05-stand.jpg.
- No nameplate in frame.

## What was not seen

- Any stride writer taking the hips on pure strafe.

## Result

**PASS** - All Shot 08 checks pass. Facing offset +/-10 deg is the side lean read, not a turn toward travel.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
