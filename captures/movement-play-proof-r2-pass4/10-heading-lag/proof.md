# Shot 10 - one-frame heading lag (attribute record) - movement Play proof R2 pass 4

- **Result:** PASS
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/10-heading-lag/f01-lag-W.jpg`
  - `captures/movement-play-proof-r2-pass4/10-heading-lag/f02-lag-WA-first.jpg`
  - `captures/movement-play-proof-r2-pass4/10-heading-lag/f03-lag-WA-steady.jpg`
  - `captures/movement-play-proof-r2-pass4/10-heading-lag/f04-lag-A-first.jpg`
  - `captures/movement-play-proof-r2-pass4/10-heading-lag/f05-lag-A-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_Heading vs HG_PoseDirection on change frame | lag at most one frame; agree in steady motion; fail if disagree >1 frame or stay stale | no disagree rows in 30 Hz probe on either change (W->WA mismatch rows 0; WA->A 0); both attributes switch in the same probe row (W->WA at +0.134 s; WA->A at +0.133 s); steady disagreement 0 / 0 | PASS |

## What the frames and readings show

- HG_Heading and HG_PoseDirection read the same row in every moving probe sample through both changes.
- No stale heading and no disagreement beyond zero frames at the 30 Hz probe rate.
- No nameplate in frame.

## What was not seen

- A one-frame 60 Hz lag; a 30 Hz probe can miss a single 60 Hz frame.

## Result

**PASS** - Pass by the recorded criterion (no disagreement beyond one frame; steady agrees). The known one-frame lag was not observed at 30 Hz probe sampling.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
