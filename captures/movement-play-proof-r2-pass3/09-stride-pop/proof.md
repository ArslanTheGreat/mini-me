# Shot 09 - stride-pop look - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clips 8865-8867 direction changes
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on knee height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/09-stride-pop/f01-pop-fwd-contact.jpg`
  - `captures/movement-play-proof-r2-pass3/09-stride-pop/f02-pop-S-first.jpg`
  - `captures/movement-play-proof-r2-pass3/09-stride-pop/f03-pop-S-steady.jpg`
  - `captures/movement-play-proof-r2-pass3/09-stride-pop/f04-pop-SA-first.jpg`
  - `captures/movement-play-proof-r2-pass3/09-stride-pop/f05-pop-SA-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| forward-to-back row-change foot offset jump | record observed pop (recorded record 0.255 walk / 0.314 sprint) | row change backRight -> back: dL 0.621 / dR 0.033 studs, separation jump 0.588; transition window max dL 2.069, dsep 1.864; steady back one-frame dL median 0.636 max 2.297; phase delta 0.222 vs steady max step 0.320 | FAIL |
| forward-to-backLeft row-change foot offset jump | record observed pop (recorded 0.204 walk) | row change left -> backLeft: dL 0.717 / dR 0.678 studs, separation jump 0.040; transition window max dL 1.859, dsep 1.862; steady SA one-frame dL median 0.423 max 1.454; phase delta 0.213 vs steady max step 0.344 | FAIL |
| phase continuity | no phase reset | max phase delta 0.222 to S vs steady max step 0.320; 0.213 to SA vs steady 0.344; back separation max 1.864 studs (no leg splay) | PASS |
| look decision | one Play look written in proof.md: reads normal / reads wrong | f02 and f04 viewed: normal step, no leg splay, body pose holds; one-frame snap not visible at still frame rate | PASS |

## What the frames and readings show

- Direction change shows a short transition through intermediate rows, then the new row.
- Frames read normal: legs step normally, no wide splay, body pose holds.
- No nameplate in frame.

## What was not seen

- A row-change foot offset jump at or below the recorded 0.204-0.255; row-change jumps are 0.621/0.033 to S and 0.717/0.678 to SA, below pass 2 (1.018/1.076 and 0.618/0.558).
- A phase reset: max phase delta is within steady max step in both changes.

## Result

**FAIL** - Look decision: reads normal in the viewed frames; body pose holds and no leg splay. Phase is continuous (max delta 0.222 to S vs steady 0.320; 0.213 to SA vs steady 0.344). Raw row-change foot offset jump is dL 0.621 / dR 0.033 to S and dL 0.717 / dR 0.678 to SA, below pass 2 but still above recorded 0.255/0.204; the raw number includes normal swing (steady median 0.636/0.423), so this is a strict numeric fail, not a visible snap or pose break.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
