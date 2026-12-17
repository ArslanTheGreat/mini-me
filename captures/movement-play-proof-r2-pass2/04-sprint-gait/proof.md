# Shot 04 - sprint gait and 8 s hold at 26 - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8866 (sprint)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X), FOV 58 override. Nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera not reachable under camera-relative controls; rear-quarter follow used. Camera FOV fixed at 58, so the 70->78 gameplay FOV is read from HG_PoseFov only.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/04-sprint-gait/f01-sprint-start.jpg`
  - `captures/movement-play-proof-r2-pass2/04-sprint-gait/f02-sprint-contact.jpg`
  - `captures/movement-play-proof-r2-pass2/04-sprint-gait/f03-sprint-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass2/04-sprint-gait/f04-sprint-held-8s.jpg`
  - `captures/movement-play-proof-r2-pass2/04-sprint-gait/f05-sprint-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| sprint speed held 8 s | 25.5-26.5 at every sample across 8 s; 26 locked | per-second ground speeds: 26.01, 25.98, 26.03, 26.00, 26.01, 26.04, 26.06, 25.81; speed attr 26.0; HG_Sprint true +0.068 to +8.084 s (8.016 s); speed >=25.9 for 7.916 s; drop below 25 at +8.117 s | PASS |
| sprint gear start / ease | 25.5 start, 0.45 s ease | first moving sample +0.134 s at 25.39; 26.0 by +0.168 s; poseSpeed max 27.8; humanoid max 26.0; no 29 overshoot; 0.45 s ease not seen | FAIL |
| planted share | >= 0.70 | 0.915 (left 0.938, right 0.897) | PASS |
| planted foot slide | <= 0.02 of one body step | median 0.0592 of a step (0.1485 studs), max 0.1029, path 0.0881; 41 planted runs | FAIL |
| contact separation | 2.51 studs (pass 2.35-2.67) | near-contact median 2.331 studs (range 1.923-2.543, n 17); strideSep attr median 2.51 | FAIL |
| swing sole rise | 1.167 studs, flag near 1.18 (pass 0.88-1.18) | 0.848 studs above ground (range 0.022-0.87) | FAIL |
| HG_StrideCadence | 5.18 cycles/s (pass 5.0-5.3) | median 5.47, mean 5.43 cycles/s; phase cadence 5.233 | FAIL |
| lean / FOV record | record both reads; repo 30-35, handoff 18-20, old Play ~15; FOV 70->78 | poseLean mean 7.965 max 8.0; torso lean 15.0 deg; HG_PoseFov rest 70.0 -> sprint 75.0-77.0 (mean 76.007); proof camera FOV 58 fixed | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 200/200; active 1 | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.101 s after stop tag (+0.134 s after last moving sample); stride inactive +0.134 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Sprint reaches 26 studs/s and holds inside 25.5-26.5 at every 1 s sample; HG_Sprint holds 8.016 s and speed drops below 25 at +8.117 s.
- No 29 overshoot: humanoid speed max 26.0, poseSpeed max 27.8.
- Frames show a normal sprint swing with soles about 0.85 studs above ground; legs do not splay wide.
- No nameplate in frame.

## What was not seen

- A 0.45 s start ease; speed reaches 26 by +0.168 s.
- Contact separation inside 2.35-2.67 (2.331 near miss); strideSep attribute is 2.51.
- Swing sole inside 0.88-1.18 (0.848).
- Gameplay FOV 78 on the camera (proof camera fixed at 58); gameplay FOV read from HG_PoseFov.

## Result

**FAIL** - Speed hold, planted share, lean/FOV record and stop pass. Planted slide 0.0592 of a step fails. Contact separation 2.331 is 0.019 below the 2.35 band while strideSep attr is 2.51. Sole rise 0.848 is below 0.88. Cadence attribute 5.47 fails 5.0-5.3 while phase cadence 5.233 passes; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band. Start ease is about 0.13-0.17 s, not 0.45 s; no 29 overshoot.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
