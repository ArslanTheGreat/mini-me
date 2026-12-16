# Movement R6 round 17 - Back reversal 46 degrees off travel

- **Status:** REAL PLAY (read-only Studio Play proof). Source was synced in Edit before Play from `6011ff69ab11dd888e82d877419b642d5f5f3068` (27 owned modules, all readback `same=True`); no save and no publish.
- **Studio owner:** BUCK (Buffy). Round 7 lock taken 21:37 UTC was left untouched; no round 7 Play session was running. `SAVE-LOCK.md` was not edited (holder none since 22:14 UTC). `BOARD-BOOFY.md` untouched.
- **Play pass:** one movement Play pass shared by rounds 16-20; 5 frames pulled for this round. Timeouts: 0.
- **Clip target:** Back reversal 46 degrees off travel (owner clip 8865/8866 movement turns; open fault: turn responsiveness on reversal).
- **Clip source:** owner clips 8865-8868 study sheets in `clip-study-sheets-31-frames-pages.pdf` and `buffy-notes.md`; local comparison sheets in `.tmp_move/clip_sheets/`.
- **Change tested:** Read-only Play capture on synced HEAD 6011ff69 (27 owned modules readback same=True in Edit; no save, no publish).
- **Measured:** `{"back_steady": {"headingAngle_mean": 180.0, "off_travel_mean": 180.0, "poseLean_mean": 3.58, "speed_mean": 18.0}, "facing_vs_velocity_deg": "0.0 forward before reversal, then 180.0 from +0.134 s onward (steady backpedal 180 by design)", "forward_speed": 18.0, "heading_angle_deg": {"+0.134s": 52.5, "+0.168s": 112.0, "+0.200s": 144.7, "+0.233s": 161.3, "+0.301s": 174.7, "+0.568s": 180.0}, "reversed_at_s": 0.134, "reversed_speed": 17.93, "speed_min_after_input": 0.1, "speed_min_at_s": 0.101}`
- **Frames (local only, not committed):** `C:/Users/tahas/OneDrive/Documents/hiddengems/mini-me/captures/movement-r6/round-17/f01-forward.jpg`, `C:/Users/tahas/OneDrive/Documents/hiddengems/mini-me/captures/movement-r6/round-17/f02-reversal-start.jpg`, `C:/Users/tahas/OneDrive/Documents/hiddengems/mini-me/captures/movement-r6/round-17/f03-reversal-mid.jpg`, `C:/Users/tahas/OneDrive/Documents/hiddengems/mini-me/captures/movement-r6/round-17/f04-reversal-settle.jpg`, `C:/Users/tahas/OneDrive/Documents/hiddengems/mini-me/captures/movement-r6/round-17/f05-backpedal.jpg`
- **What the frames show:** Five frames pulled from the one movement Play pass: forward, reversal start, reversal mid, reversal settle, backpedal; the body turns all the way to a 180 degree backpedal, not a 46 degree off-travel reversal.
- **Saw:** forward walk frame before reversal; reversal start and mid frames showing the body turn through the reversal; settle and backpedal frames with the body travelling backward; HUD left panel overlaps some of the view; camera is rear-right 3/4.
- **Did not see:** no sustained 46 degree facing-vs-travel or heading angle; no side-on reversal strip matching the owner's clip.
- **Mismatches vs clips:** No 46 degree off-travel residual: facing vs velocity flips 0 -> 180 in 0.134 s and stays 180 in steady backpedal; Heading angle passes near 46 degrees only briefly around +0.13 s (52.5 at +0.134 s), then continues to 180; Backpedal steady off-travel is 180 degrees, not 46.
- **Result:** FAIL.
- **Saved version unchanged:** PlaceVersion stayed 755 before and after the readback/Play; `SAVE-LOCK.md` last saved v757 and published v681; no SAVE-LOCK edit, no save, no publish.
- **Proof files:** `captures/movement-r6/round-17/proof.md`, `captures/movement-r6/round-17/proof.json`.
