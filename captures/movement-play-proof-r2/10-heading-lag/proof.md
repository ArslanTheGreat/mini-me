# Shot 10 - one-frame heading lag (attribute record) - movement Play proof R2

- **Result:** PASS
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2/10-heading-lag/f01-lag-W.jpg`
  - `captures/movement-play-proof-r2/10-heading-lag/f02-lag-WA-first.jpg`
  - `captures/movement-play-proof-r2/10-heading-lag/f03-lag-WA-steady.jpg`
  - `captures/movement-play-proof-r2/10-heading-lag/f04-lag-A-first.jpg`
  - `captures/movement-play-proof-r2/10-heading-lag/f05-lag-A-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_Heading vs HG_PoseDirection on change frame | lag at most one frame; agree in steady motion; fail if disagree >1 frame or stay stale | no disagree rows in 30 Hz probe on either change; both attributes switch in the same probe row (W->WA at +0.100 s; WA->A at +0.132 s); steady disagreement 0 | PASS |

## What the frames and readings show

- HG_Heading and HG_PoseDirection read the same row in every moving probe sample through both changes.
- No stale heading and no disagreement beyond zero frames at the 30 Hz probe rate.
- No nameplate in frame.

## What was not seen

- A one-frame 60 Hz lag; a 30 Hz probe can miss a single 60 Hz frame.

## Result

**PASS** - Pass by the recorded criterion (no disagreement beyond one frame; steady agrees). The known one-frame lag was not observed at 30 Hz probe sampling.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
