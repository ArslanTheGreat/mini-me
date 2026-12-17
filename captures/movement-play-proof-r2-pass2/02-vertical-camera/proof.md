# Shot 02 - vertical camera direction rows - movement Play proof R2 pass 2

- **Result:** PASS
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Pole camera pitched straight down (look straight down, up = (0,0,-1)). Nameplate/GUI hidden.
- **Camera deviation:** Scripted pole camera; not a right-stick or menu pitch.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/02-vertical-camera/f01-pole-rest.jpg`
  - `captures/movement-play-proof-r2-pass2/02-vertical-camera/f02-pole-W.jpg`
  - `captures/movement-play-proof-r2-pass2/02-vertical-camera/f03-pole-S.jpg`
  - `captures/movement-play-proof-r2-pass2/02-vertical-camera/f04-pole-A.jpg`
  - `captures/movement-play-proof-r2-pass2/02-vertical-camera/f05-pole-D.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection under pole camera | W forward, S back, A left, D right | steady rows: W forward 56/56; S back 60/60; A left 58/58; D right 57/57; start-ease rows only before steady | PASS |
| S under pole camera | back row, body keeps camera facing, no 180 spin | back row; facing median 0.0 deg; no 180 spin | PASS |
| A / D under pole camera | strafe keeps camera facing, stock clip | left/right; facing median +10.0 / -10.0 deg side lean; HG_StrideActive false; stock clip | PASS |
| speed | 18 locked | 18.23 / 18.14 / 18.08 / 18.03 studs/s | PASS |

## What the frames and readings show

- Input names match camera-relative rows under the straight-down pole camera.
- S reads back and does not spin the body.
- A and D keep HG_StrideActive false; the body leans 10 degrees but does not face travel.
- No nameplate in frame.

## What was not seen

- The camera was scripted; a manual stick pitch was not used.

## Result

**PASS** - Pole camera proved the four direction rows. Start-ease rows occur before steady motion; steady rows match 100%.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
