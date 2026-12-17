# Shot 09 - stride-pop look - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clips 8865-8867 direction changes
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on knee height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/09-stride-pop/f01-pop-fwd-contact.jpg`
  - `captures/movement-play-proof-r2-pass4/09-stride-pop/f02-pop-S-first.jpg`
  - `captures/movement-play-proof-r2-pass4/09-stride-pop/f03-pop-S-steady.jpg`
  - `captures/movement-play-proof-r2-pass4/09-stride-pop/f04-pop-SA-first.jpg`
  - `captures/movement-play-proof-r2-pass4/09-stride-pop/f05-pop-SA-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| forward-to-back row-change foot offset jump | record observed pop (recorded record 0.255 walk / 0.314 sprint) | row change backRight -> back: dL 0.603 / dR 0.448 studs, separation jump 1.051; transition window max dL 2.035, dsep 1.948; steady back one-frame dL median 0.684 max 2.035; phase delta 0.220 vs steady max step 0.278 | FAIL |
| forward-to-backLeft row-change foot offset jump | record observed pop (recorded 0.204 walk) | row change left -> backLeft: dL 1.382 / dR 0.728 studs, separation jump 1.004; transition window max dL 1.802, dsep 1.722; steady SA one-frame dL median 0.369 max 1.344; phase delta 0.243 vs steady max step 0.243 | FAIL |
| phase continuity | no phase reset | max phase delta 0.220 to S vs steady max step 0.278; 0.243 to SA vs steady 0.243; back separation max 1.948 studs (no leg splay) | PASS |
| look decision | one Play look written in proof.md: reads normal / reads wrong | f02 and f04 viewed: normal step, no leg splay, body pose holds; one-frame snap not visible at still frame rate | PASS |

## What the frames and readings show

- Direction change shows a short transition through intermediate rows, then the new row.
- Frames read normal: legs step normally, no wide splay, body pose holds.
- No nameplate in frame.

## What was not seen

- A row-change foot offset jump at or below the recorded 0.204-0.255; row-change jumps are 0.603/0.448 to S and 1.382/0.728 to SA (pass 3: 0.621/0.033 and 0.717/0.678; pass 2: 1.018/1.076 and 0.618/0.558).
- A phase reset: max phase delta is within steady max step in both changes.

## Result

**FAIL** - Look decision: reads normal in the viewed frames; body pose holds and no leg splay. Phase is continuous (max delta 0.220 to S vs steady 0.278; 0.243 to SA vs steady 0.243). Raw row-change foot offset jump is dL 0.603 / dR 0.448 to S and dL 1.382 / dR 0.728 to SA: lower than pass 2 on S and dL of SA, higher than pass 3 on both, still above recorded 0.255/0.204; the raw number includes normal swing (steady median 0.684/0.369), so this is a strict numeric fail, not a visible snap or pose break.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
