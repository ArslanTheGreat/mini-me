# Shot 09 - stride-pop look - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clips 8865-8867 direction changes
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on knee height.
- **Frames:**
  - `captures/movement-play-proof-r2/09-stride-pop/f01-pop-fwd-contact.jpg`
  - `captures/movement-play-proof-r2/09-stride-pop/f02-pop-S-first.jpg`
  - `captures/movement-play-proof-r2/09-stride-pop/f03-pop-S-steady.jpg`
  - `captures/movement-play-proof-r2/09-stride-pop/f04-pop-SA-first.jpg`
  - `captures/movement-play-proof-r2/09-stride-pop/f05-pop-SA-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| forward-to-back offset jump | record observed pop on screen (recorded record 0.255 walk / 0.314 sprint); no change expected | observed one-frame foot offset jump 1.29 studs (left foot) and separation jump 2.91 studs at +0.165 s when row reaches back; larger than recorded 0.255 | FAIL |
| forward-to-backLeft jump | record observed pop (recorded 0.204 walk) | observed one-frame foot offset jump 0.85 studs at +0.134 s; larger than recorded 0.204 | FAIL |
| look decision | one Play look written in proof.md with "reads wrong / not visible"; fail only if foot jumps much larger than recorded or body breaks pose | reads wrong: legs splay to near-horizontal (foot separation 4.1-4.2 studs) with oversized white soles; body pose breaks; snap is 3-5x the recorded offset jump | FAIL |

## What the frames and readings show

- Direction change shows a short transition through intermediate rows, then a large leg snap to the new row.
- Frames read wrong: legs stretch far apart, white shoes look oversized, and the stance reads broken, not a short 0.2-0.3 stud stride snap.
- No nameplate in frame.

## What was not seen

- A short 0.204-0.255 stud pop; observed jumps are 0.85-1.29 studs and the body breaks pose.
- Fixed side-on knee-height camera (rear-quarter follow used).

## Result

**FAIL** - Look decision: reads wrong. The known stride pop is much larger than the recorded 0.204-0.255 studs and the body pose breaks; this is more than the known record.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
