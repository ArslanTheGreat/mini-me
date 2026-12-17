# Shot 04 - sprint gait and 8 s hold at 26 - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8866 (sprint)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X), FOV 58 override. Nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera not reachable under camera-relative controls; rear-quarter follow used. Camera FOV fixed at 58, so the 70->78 gameplay FOV is read from HG_PoseFov only.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/04-sprint-gait/f01-sprint-start.jpg`
  - `captures/movement-play-proof-r2-pass3/04-sprint-gait/f02-sprint-contact.jpg`
  - `captures/movement-play-proof-r2-pass3/04-sprint-gait/f03-sprint-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass3/04-sprint-gait/f04-sprint-held-8s.jpg`
  - `captures/movement-play-proof-r2-pass3/04-sprint-gait/f05-sprint-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| sprint speed held 8 s | 25.5-26.5 at every sample across 8 s; 26 locked | per-second ground speeds: 25.99, 26.02, 26.03, 26.01, 25.93, 26.02, 26.14, 25.66; speed attr 26.0; HG_Sprint true +0.068 to +8.067 s (7.999 s); speed >=25.9 for 7.899 s; drop below 25 at +8.100 s | PASS |
| sprint gear start / ease | 25.5 start, 0.45 s ease | first moving sample +0.135 s at 14.38; 26.0 by +0.168 s; poseSpeed max 27.9; humanoid max 26.0; no 29 overshoot; 0.45 s ease not seen | FAIL |
| planted share | >= 0.70 | 0.940 (left 0.935, right 0.944) | PASS |
| planted foot slide | <= 0.02 of one body step | median 0.0722 of a step (0.1812 studs), max 0.1170, path 0.0950; 38 planted runs | FAIL |
| contact separation | 2.51 studs (pass 2.35-2.67) | near-contact median 2.265 studs (range 1.822-2.522, n 18); strideSep attr median 2.51 | FAIL |
| swing sole rise | 1.167 studs, flag near 1.18 (pass 0.88-1.18) | 0.873 studs above ground (foot y range 0.007-0.880) | FAIL |
| HG_StrideCadence | 5.18 cycles/s (pass 5.0-5.3) | attr median 5.29, mean 5.33 cycles/s; phase cadence 5.232 | PASS |
| lean / FOV record | record both reads; FOV 70->78 | poseLean mean 7.98 max 8.0; torso lean 15.0 deg; HG_PoseFov rest 70.0 -> sprint 74.8-77.0 (mean 75.94); proof camera FOV 58 fixed | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 198/198; active [1.0] | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.101 s after stop tag (+0.134 s after last moving sample); stride inactive +0.166 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Sprint reaches 26 studs/s and holds inside 25.5-26.5 at every 1 s sample.
- No 29 overshoot: humanoid speed max 26.0, poseSpeed max 27.9.
- Frames show a normal sprint swing; legs do not splay wide.
- No nameplate in frame.

## What was not seen

- A 0.45 s start ease; speed reaches 26 by +0.168 s.
- Contact separation inside 2.35-2.67 (2.265 near miss); strideSep attr is 2.51.
- Swing sole inside 0.88-1.18 (0.873).
- Gameplay FOV 78 on the camera (proof camera fixed at 58); gameplay FOV read from HG_PoseFov.

## Result

**FAIL** - Speed hold, planted share, cadence, lean/FOV record and stop pass. Planted slide 0.0722 of a step fails <=0.02. Contact separation 2.265 is 0.085 below the 2.35 band while strideSep attr is 2.51. Sole rise 0.873 is below 0.88. Start ease is about 0.14-0.17 s, not 0.45 s; no 29 overshoot. Cadence attribute 5.29 and phase 5.232 both sit inside 5.0-5.3 in this pass.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
