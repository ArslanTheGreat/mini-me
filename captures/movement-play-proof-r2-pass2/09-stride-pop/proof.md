# Shot 09 - stride-pop look - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clips 8865-8867 direction changes
- **Camera:** Scripted proof camera: hip-height rear-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear-quarter follow, not fixed side-on knee height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/09-stride-pop/f01-pop-fwd-contact.jpg`
  - `captures/movement-play-proof-r2-pass2/09-stride-pop/f02-pop-S-first.jpg`
  - `captures/movement-play-proof-r2-pass2/09-stride-pop/f03-pop-S-steady.jpg`
  - `captures/movement-play-proof-r2-pass2/09-stride-pop/f04-pop-SA-first.jpg`
  - `captures/movement-play-proof-r2-pass2/09-stride-pop/f05-pop-SA-steady.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| forward-to-back offset jump | record observed pop on screen (recorded record 0.255 walk / 0.314 sprint); no change expected | raw one-frame foot offset jump 1.018 left / 1.076 right studs at row change to back; separation jump 1.816; above recorded 0.255 but below old 1.29; within steady back swing (median 0.679, max 2.118); phase delta 0.271 equals steady max 0.271; pose holds | FAIL |
| forward-to-backLeft jump | record observed pop (recorded 0.204 walk) | raw one-frame foot offset jump 0.618 left / 0.558 right studs at row change to backLeft; separation jump 1.176; above recorded 0.204 but below old 0.85; within steady SA swing (median 0.416, max 1.655); phase delta 0.199 vs steady max 0.202; pose holds | FAIL |
| look decision | one Play look written in proof.md with "reads wrong / not visible"; fail only if foot jumps much larger than recorded or body breaks pose | reads normal in five stills; no leg splay (back separation max 1.916) and body pose holds; one-frame snap not visible at still frame rate; phase continuous, no reset | PASS |

## What the frames and readings show

- Direction change shows a short transition through intermediate rows, then the new row.
- Frames read normal: legs step normally, no wide splay, body pose holds.
- No nameplate in frame.

## What was not seen

- A raw one-frame foot offset jump at or below the recorded 0.204-0.255; raw jumps are 0.618-1.076, below old 0.85-1.29 and inside steady swing range.
- A phase reset: max phase delta equals steady max step (0.271 to S, 0.199 to SA).
- Fixed side-on knee-height camera (rear-quarter follow used).

## Result

**FAIL** - Look decision: reads normal in five stills; body pose holds and no leg splay. Phase is continuous (max delta 0.271 to S equals steady 0.271; 0.199 to SA vs steady 0.202). Raw 30 Hz one-frame foot offset jump is 1.018/1.076 to S and 0.618/0.558 to SA, below old 1.29/0.85 but above the recorded 0.255/0.204; the raw number includes normal swing (steady median 0.679/0.416), so this is a strict numeric fail, not a visible snap or pose break.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
