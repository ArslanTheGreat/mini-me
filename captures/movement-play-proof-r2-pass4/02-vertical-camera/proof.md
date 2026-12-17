# Shot 02 - vertical camera direction rows - movement Play proof R2 pass 4

- **Result:** PASS
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Pole camera pitched straight down. Nameplate/GUI hidden.
- **Camera deviation:** Scripted pole camera; not a right-stick or menu pitch.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/02-vertical-camera/f01-pole-rest.jpg`
  - `captures/movement-play-proof-r2-pass4/02-vertical-camera/f02-pole-W.jpg`
  - `captures/movement-play-proof-r2-pass4/02-vertical-camera/f03-pole-S.jpg`
  - `captures/movement-play-proof-r2-pass4/02-vertical-camera/f04-pole-A.jpg`
  - `captures/movement-play-proof-r2-pass4/02-vertical-camera/f05-pole-D.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection / stride forward | forward row, stride active | forward 65/65 steady rows (other rows 0, start ease); speed 18.17; facing median 0.0 deg; heading mismatch 0; strideActive [0.0, 1.0] | PASS |
| HG_PoseDirection / stride back | back row, stride active | back 63/67 steady rows (other rows 4, start ease); speed 18.15; facing median 0.0 deg; heading mismatch 0; strideActive [0.0, 1.0] | PASS |
| HG_PoseDirection / stride left | left row, stock clip (stride inactive) | left 63/66 steady rows (other rows 3, start ease); speed 18.16; facing median 10.0 deg; heading mismatch 0; strideActive [0.0] | PASS |
| HG_PoseDirection / stride right | right row, stock clip (stride inactive) | right 63/66 steady rows (other rows 3, start ease); speed 18.16; facing median -10.0 deg; heading mismatch 0; strideActive [0.0] | PASS |

## What the frames and readings show

- Input names match camera-relative rows under the straight-down pole camera.
- S reads back and does not spin the body.
- A and D keep HG_StrideActive false; the body leans 10 degrees but does not face travel.

## What was not seen

- A manual stick pitch; the camera was scripted.

## Result

**PASS** - Pole camera proved the four direction rows. Steady rows match 100%.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
