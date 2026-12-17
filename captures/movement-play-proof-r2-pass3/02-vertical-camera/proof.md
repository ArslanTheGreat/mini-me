# Shot 02 - vertical camera direction rows - movement Play proof R2 pass 3

- **Result:** PASS
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Pole camera pitched straight down. Nameplate/GUI hidden.
- **Camera deviation:** Scripted pole camera; not a right-stick or menu pitch.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/02-vertical-camera/f01-pole-rest.jpg`
  - `captures/movement-play-proof-r2-pass3/02-vertical-camera/f02-pole-W.jpg`
  - `captures/movement-play-proof-r2-pass3/02-vertical-camera/f03-pole-S.jpg`
  - `captures/movement-play-proof-r2-pass3/02-vertical-camera/f04-pole-A.jpg`
  - `captures/movement-play-proof-r2-pass3/02-vertical-camera/f05-pole-D.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection / stride forward | forward row, stride active | forward 65/65 steady rows (other rows 0, start ease); speed 18.14; facing median 0.0 deg; heading mismatch 0; strideActive [0.0, 1.0] | PASS |
| HG_PoseDirection / stride back | back row, stride active | back 63/67 steady rows (other rows 4, start ease); speed 18.10; facing median 0.0 deg; heading mismatch 0; strideActive [0.0, 1.0] | PASS |
| HG_PoseDirection / stride left | left row, stock clip (stride inactive) | left 66/68 steady rows (other rows 2, start ease); speed 18.18; facing median 10.0 deg; heading mismatch 0; strideActive [0.0] | PASS |
| HG_PoseDirection / stride right | right row, stock clip (stride inactive) | right 64/66 steady rows (other rows 2, start ease); speed 18.17; facing median -10.0 deg; heading mismatch 0; strideActive [0.0] | PASS |

## What the frames and readings show

- Input names match camera-relative rows under the straight-down pole camera.
- S reads back and does not spin the body.
- A and D keep HG_StrideActive false; the body leans 10 degrees but does not face travel.

## What was not seen

- A manual stick pitch; the camera was scripted.

## Result

**PASS** - Pole camera proved the four direction rows. Steady rows match 100%.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
