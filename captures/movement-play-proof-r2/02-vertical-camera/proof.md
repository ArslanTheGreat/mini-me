# Shot 02 - vertical camera direction rows - movement Play proof R2

- **Result:** PASS
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Pole camera pitched straight down (look straight down, up = (0,0,-1)). Nameplate/GUI hidden.
- **Camera deviation:** Scripted pole camera; not a right-stick or menu pitch.
- **Frames:**
  - `captures/movement-play-proof-r2/02-vertical-camera/f01-pole-rest.jpg`
  - `captures/movement-play-proof-r2/02-vertical-camera/f02-pole-W.jpg`
  - `captures/movement-play-proof-r2/02-vertical-camera/f03-pole-S.jpg`
  - `captures/movement-play-proof-r2/02-vertical-camera/f04-pole-A.jpg`
  - `captures/movement-play-proof-r2/02-vertical-camera/f05-pole-D.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection under pole camera | W forward, S back, A left, D right | W forward 63/63; S back 61/64 plus 3 ease rows; A left 62/64 plus 2 ease rows; D right 61/64 plus 3 ease rows | PASS |
| S under pole camera | back row, body keeps camera facing, no 180 spin | back row; facing median 0.0 deg; 3 ease rows right/backRight then steady back | PASS |
| A / D under pole camera | strafe keeps camera facing, stock clip | left/right; facing median +10.0 / -10.0 deg side lean; HG_StrideActive false; stock clip | PASS |
| speed | 18 locked | 18.08 / 18.04 / 18.16 / 18.18 studs/s | PASS |

## What the frames and readings show

- Input names match camera-relative rows under the straight-down pole camera.
- S reads back and does not spin the body.
- A and D keep HG_StrideActive false; the body leans 10 degrees but does not face travel.
- No nameplate in frame.

## What was not seen

- The camera was scripted; a manual stick pitch was not used.

## Result

**PASS** - Pole camera proved the four direction rows. W had one start-ease facing sample -85 deg; steady W median is 0.0 deg.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
