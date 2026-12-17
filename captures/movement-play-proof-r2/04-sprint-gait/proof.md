# Shot 04 - sprint gait and 8 s hold at 26 - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8866 (sprint)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X), FOV 58 override. Nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera not reachable under camera-relative controls; rear-quarter follow used. Camera FOV fixed at 58, so the 70->78 gameplay FOV is read from HG_PoseFov only.
- **Frames:**
  - `captures/movement-play-proof-r2/04-sprint-gait/f01-sprint-start.jpg`
  - `captures/movement-play-proof-r2/04-sprint-gait/f02-sprint-contact.jpg`
  - `captures/movement-play-proof-r2/04-sprint-gait/f03-sprint-swing-sole.jpg`
  - `captures/movement-play-proof-r2/04-sprint-gait/f04-sprint-held-8s.jpg`
  - `captures/movement-play-proof-r2/04-sprint-gait/f05-sprint-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| sprint speed held 8 s | 25.5-26.5 at every sample across 8 s; 26 locked | per-second ground speeds: 26.54, 25.91, 26.02, 25.98, 26.01, 26.09, 26.01, 25.76; speed attr 26.0; sample 1 is +0.04 over 26.5 | FAIL |
| sprint gear start / ease | 25.5 start, 0.45 s ease; record at start | poseSpeed 3.2->13.8->20.2->23.0->27.3->28.8->26.0 over 0.20 s; humanoid speed 27.68->29.0->26.0 by +0.20 s; overshoot to 29.0; 0.45 s ease not seen | FAIL |
| planted share | >= 0.70 | 0.196 (left 0.205, right 0.190) | FAIL |
| planted foot slide | <= 0.02 of one body step | 0.069 of a step (0.172 studs, 1 planted run); mean slip ratio 1.163 | FAIL |
| contact separation | 2.51 studs (pass 2.35-2.67) | 4.18 studs max front-to-back foot distance | FAIL |
| swing sole rise | 1.167 studs, flag near 1.18 (pass 0.88-1.18) | 3.06 studs above ground | FAIL |
| HG_StrideCadence | 5.18 cycles/s (pass 5.0-5.3) | median 5.16, mean 5.312 cycles/s | PASS |
| lean / FOV record | record both reads; repo 30-35, handoff 18-20, old Play ~15; FOV 70->78 | poseLean mean 7.92 max 8.0; torso lean 15.0 deg; HG_PoseFov rest 70.0 -> sprint 74.4-76.2 (mean 75.48); proof camera FOV 58 fixed | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 203/203; active 1; stride target 5.02 median | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.067 s; stride inactive +0.099 s; root drift 0.0 studs | PASS |

## What the frames and readings show

- Sprint reaches 26 studs/s and holds about 7.94 s of HG_Sprint before stamina drops speed to 18 at +7.97 s.
- Legs swing far wider than the 2.51 target: foot separation reaches 4.18 studs and soles lift 3.06 studs.
- Start burst overshoots to poseSpeed 28.8/29.0 in the first 0.2 s.
- No nameplate in frame.

## What was not seen

- A sprint speed hold that stays inside 25.5-26.5 at the first 1 s sample (26.54).
- A 0.45 s smooth start ease; the start burst is about 0.2 s with overshoot.
- Gameplay FOV 78 on the camera (proof camera fixed at 58); gameplay FOV read from HG_PoseFov.

## Result

**FAIL** - Hold lasts 7.94 s in HG_Sprint and 7.97 s until speed drops; stamina exhaustion cuts speed to 18 while Shift+W is still held. First 1 s ground sample 26.54 fails the 25.5-26.5 hold check by 0.04.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
