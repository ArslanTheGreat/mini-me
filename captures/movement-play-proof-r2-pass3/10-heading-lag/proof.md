# Shot 10 - one-frame heading lag (attribute record) - movement Play proof R2 pass 3

- **Result:** PASS
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/10-heading-lag/f01-lag-W.jpg`
  - `captures/movement-play-proof-r2-pass3/10-heading-lag/f02-lag-WA-first.jpg`
  - `captures/movement-play-proof-r2-pass3/10-heading-lag/f03-lag-WA-steady.jpg`
  - `captures/movement-play-proof-r2-pass3/10-heading-lag/f04-lag-A-first.jpg`
  - `captures/movement-play-proof-r2-pass3/10-heading-lag/f05-lag-A-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_Heading vs HG_PoseDirection on change frame | lag at most one frame; agree in steady motion; fail if disagree >1 frame or stay stale | no disagree rows in 30 Hz probe on either change (W->WA mismatch rows 0; WA->A 0); both attributes switch in the same probe row (W->WA at +0.100 s; WA->A at +0.133 s); steady disagreement 0 / 0 | PASS |

## What the frames and readings show

- HG_Heading and HG_PoseDirection read the same row in every moving probe sample through both changes.
- No stale heading and no disagreement beyond zero frames at the 30 Hz probe rate.
- No nameplate in frame.

## What was not seen

- A one-frame 60 Hz lag; a 30 Hz probe can miss a single 60 Hz frame.

## Result

**PASS** - Pass by the recorded criterion (no disagreement beyond one frame; steady agrees). The known one-frame lag was not observed at 30 Hz probe sampling.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
