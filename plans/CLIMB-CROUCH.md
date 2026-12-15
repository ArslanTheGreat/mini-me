# CLIMB-CROUCH - climbing, crouch and prone

Spec only. No game code. Master: "add climbing mechanics to that list as well" and "and a crouch and also laying on floor crouch".

## 1. Climbing

- Input: hold forward into a wall with the left thumb stick; keep holding to move up. One thumb, no new button. Release to stop.
- Grab: a forward ray **3.0 studs** from the chest; the wall must be within **10° of vertical** and the top no more than **8.0 studs** above the feet.
- Speed: **10 studs/s** up (under sprint 26). Top: at the edge, move **1.5 studs** onto the ledge in **0.25 s** and stop standing at walk 18.
- Drop: release forward or press jump; fall straight down, no launch. No auto-grab again until the wall is left and touched again.
- Stamina: **1.25× sprint drain** (full bar 6.4 s); at zero, drop off. Refill same as sprint: 0.6 s pause then 6.0 s to full.
- R6 pose: `Left Shoulder`/`Right Shoulder` X -60°/-45° alternating, `Left Hip`/`Right Hip` X 20°/10°, `Neck` X -6°, torso 4° to the wall. No elbows or knees in R6; no new animation asset.
- Cannot climb: ceilings or undersides; slopes flatter than **10° from vertical** (80° from the floor); any mine seam, mine wall or `Cavern`/`BETA_Nodes` part; moving parts; other players.

## 2. Crouch and prone

- Input: a small CROUCH hold, then hold again or push forward for prone; no control exists today, so it goes on Boofy's HUD list, not ours. One thumb, no new HUD from us.
- Crouch: **3.2 studs tall** (root down **1.8**), speed **10 studs/s**. Prone: **1.0 stud tall** (root down **4.0**), speed **6 studs/s**.
- Camera: stay in the existing third-person chase; no camera roll, pitch or zoom write. The default chase follows the lowered root, and the boom stops at **2.0 studs** from the head, never inside the body.
- R6 crouch: `Left Hip`/`Right Hip` X 35°, torso lean 8°, `Left Shoulder`/`Right Shoulder` X 10°, `Neck` X -8°.
- R6 prone: `RootJoint` pitch 85° forward, `Neck` X -25°, `Left Shoulder`/`Right Shoulder` X 20°, `Left Hip`/`Right Hip` X 5°. No new animation asset.
- Getting up: prone goes to crouch first, then stand; needs **2.0 studs** clear above the head. If blocked, stay down.
- Stamina: crouch-walk **0.5× sprint drain** (16 s full); prone-crawl **0.75×** (10.7 s full). At zero, stand at 18; no crouch or prone again until the bar is full. Refill same 0.6 s pause and 6.0 s.
- Clips: follow `8866` for the slight forward lean and that the stamina bar exists; leave its 16° sprint start and 20-frame cadence. The `8867` sheet is not in this repo, so no crouch number is claimed from it yet; foot IK uses `d-8868`: follow the **0.55-stud tread** and **55-65° knee**; leave the old **1.20-stud step-up**.

## 3. Shared rules

- Walk 18, sprint 26, burst 29 for 0.53 s, locked turn, double-jump 6-frame 65° tuck, wind 32 streaks, crater ring 5.34 plus 16 chunks: all stay.
- HUD and Boofy's files stay. No new `ScreenGui`, no new part, no new sound, no new asset.
- Stamina pays for all three: climb, crouch-walk and prone-crawl. Refill is the same 0.6 s pause and 6.0 s to full; a zero bar forces walk 18.
- No camera read or write for roll or pitch. No input lock; the player can always release and stand.

## 4. Proof

- Climb: frame on a **6.0-stud** wall at the top; print `climb_height=6.0`, `climb_time=0.85` (0.60 climb + 0.25 mantle), and the stamina before and after.
- Crouch: frame at 3.2 studs tall; print `crouch_speed=10` over 20 studs in 2.0 s and `crouch_height=3.2`.
- Prone: frame flat at 1.0 stud; print `prone_speed=6` over 12 studs in 2.0 s and `prone_height=1.0`.
- One chase-camera frame each, no camera roll; print `HG_Stamina` and the bar state.

## 5. Order

- After the parkour vault (#9): climbing is **#10**, crouch and prone is **#11**. Both sit before ultimates (#12) and geometry (#13).
- Do climbing first: the wall ray and grab are the risk. Crouch and prone follow and reuse the Parkour slide height (2.0) and the same R6 pose.
