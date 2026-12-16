# Movement R6 rounds 16-20 - real Studio Play captures

- **Status:** REAL PLAY (read-only Studio Play proof; no source edit by the proof pass). Source synced in Edit from `6011ff69ab11dd888e82d877419b642d5f5f3068` (27 owned modules readback `same=True`); no save and no publish.
- **Studio owner:** BUCK (Buffy). Round 7 lock at 21:37 UTC left untouched; no round 7 Play session. `SAVE-LOCK.md` not edited (holder none since 22:14 UTC). `BOARD-BOOFY.md` untouched.
- **Play pass:** one movement Play pass for rounds 16-20; 5 frames per round; timeouts 0.
- **Frames root:** `captures/movement-r6/round-16` to `round-20` (JPG frames local only, not committed).
- **Clip source:** owner clips 8865-8868 study sheets `clip-study-sheets-31-frames-pages.pdf`; `buffy-notes.md`; local reference sheets `.tmp_move/clip_sheets/`.
- **Short results:**
  - Round 16 planted share: walk 0.205, sprint 0.194 at <=25% body speed vs target 0.70 -> FAIL.
  - Round 17 back reversal: facing vs velocity flips 0 -> 180 in 0.134 s; steady backpedal 180; no 46 degree off-travel -> FAIL.
  - Round 18 lean: rest poseLean 0.0; sprint poseLean 7.68 mean / 8.0 max, torso lean 14.38 mean / 15.0 max; release returns poseLean to 0.0 by +0.968 s -> PASS for rest/return; sprint lean mismatch recorded.
  - Round 19 walk/sprint stride: walk 3.36, sprint 3.31 along-travel separation vs clip 4.08 / 5.02 -> FAIL.
  - Round 20 strafe/back/crouch: strafe/back speed 18, side roll +-5 degrees, crouch rootY 1.55 vs stand 3.05, crouch walk 10.0; rear-view and white-prop occlusion limits look -> FAIL (partial look captured; occlusion and mismatches).
- **Sprint lean conflict (both kept, not picked):** repo truth 30-35 degrees (31.6 mean / 32 peak prior Play) vs handoff second read 18-20 degrees (run 8-12). Measured this pass: poseLean max 8.0 / torso lean max 15.0. Repo doc `docs/SPRINT-LEAN-CONFLICT.md` records the conflict.
- **Saved version unchanged:** PlaceVersion stayed 755 before/after; `SAVE-LOCK.md` last saved v757, published v681; no save, no publish.
- **Local data:** `captures/movement-r6/movement-numbers.txt`, `movement-probe.txt` (1996 rows), `movement-play.log` (console errors 0).
- **Runbook note:** the Play pass was run before this proof text; the five frames per round follow `docs/PLAY-PROOF-PROTOCOL.md` naming (`f01-<what>.jpg` to `f05-<what>.jpg`) and record what was captured. They do not follow the separate prescribed shot list in `docs/MOVEMENT-PLAY-PROOF.md`; no second Play pass was started to re-shoot frames.
