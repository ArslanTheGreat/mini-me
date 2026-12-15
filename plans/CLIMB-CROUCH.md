# CLIMB-CROUCH - climbing, crouch and prone

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Spec only. No game code. Master: "add climbing mechanics to that list as well" and "and a crouch and also laying on floor crouch".

## 1. What exists today (read-only)

- `Shared/Parkour.luau` is rules only, with no runtime caller (only `scripts/test/test_parkour.py`). `CFG.slide.height = 2.0`; `wallRun` rules exist (minSpeed 22, time 1.1, cooldown 0.5); `MODES` = ground, air, slide, roll, vault, dash, wallrun, off. There is no climb, crouch or prone mode, and no script applies the plan `height`.
- `client/PlayerMoves.luau` owns speed only: `apply()` sets `Humanoid.WalkSpeed` 18 walk / 26 sprint (`:40`), from Shift (`:53-65`) or the phone stick edge for 0.4 s (`:81-99`). No height, stance or camera write.
- `server/BlockyBody.luau:68` is the only height writer: on spawn it sets `Humanoid.HipHeight = Config.BLOCKY_BODY.hipHeight` 2.0 (`Config.luau:51`). Code and `docs/BLOCKY-BODY.md` call this the blocky R15 rig; no R6 code exists. Other speed writers: `TalkBox` 0 while talking, `Hoverboard` 34, `SeamRush` slow, `PickaxeSwing` restore; `MovePoseRunner` writes FOV 70 -> 78 only.
- No crouch, prone, climb or wallrun input, pose, camera height or state exists. Stamina bar per `STATE` is `client/SprintBar.luau` + `SprintStamina.luau`, not in this repo yet.

## 2. Climb numbers

- **Wall rules:** wall must be anchored, collidable, not a character and not a `Cavern`/`BETA_Nodes`/mine seam part. Forward ray **3.0 studs** from chest (root + 1.5 studs) finds the face; face is within **10° of vertical**; wall top is **2.0 to 8.0 studs** above feet; top has **2.0 studs** of walkable depth and **2.0 studs** clear above.
- **Grab:** grounded, hold the left stick forward into the wall; auto-grab, no button; takes over from sprint. No grab in air, on ceilings, undersides, moving parts or players.
- **Speed and mantle:** climb at **10 studs/s**; at the top edge, mantle **1.5 studs forward in 0.25 s**, then stand at walk **18**. A 6.0-stud wall takes 0.60 s climb + 0.25 s mantle = **0.85 s**.
- **How it ends:** release forward or press jump -> drop straight down, no launch; reach top -> mantle and stand; stamina 0 -> drop straight down at walk 18; leave the wall -> fall. No auto-regrab until forward is released or the wall is left for **0.2 s**.
- **Refusals:** wall too tall (top above **8.0 studs**): no grab, no rise; wall with no top (no top surface within **8.0 studs** above feet): no grab; wall not vertical (face more than **10°** off vertical): no grab. In all three the player stays grounded or keeps falling, with no stamina drain.
- **Pose:** shoulders X -60°/-45° alternating, hips X 20°/10°, neck X -6°, torso 4° to the wall; no elbows or knees; no new asset.

## 3. Crouch and prone on R6

- **Crouch:** total height **3.2 studs** (stand 5.0); `Humanoid.HipHeight` **2.0 -> 0.2** (down 1.8); torso tilt **12° forward**; head **2.7 studs** above ground (top 3.2), `Neck` X **-8°**; hips X 35°, shoulders X 10°. Walk speed **10 studs/s**. Camera target height **2.8 studs** above ground.
- **Prone:** total height **1.0 stud**; `HipHeight` **2.0 -> 0.1** (down 1.9) plus `RootJoint` pitch **85° forward**; head **0.7 studs** above ground, `Neck` X **-25°**; hips X 5°, shoulders X 20°. Crawl speed **6 studs/s**. Camera target height **1.6 studs** above ground.
- **From behind:** crouch is a compact 3.2-stud block, shoulders rolled forward and head at 2.7; prone is a flat 1.0-stud block, back nearly horizontal, head low ahead and straight legs trailing behind. R6 has no knees or elbows, so nothing bends; all shortening is `HipHeight` plus torso and head tilt.
- **Camera and stand:** keep third person; same zoom and distance, no roll or pitch write, boom never closer than **2.0 studs** from the head. Hold the camera target with `Humanoid.CameraOffset.Y`. Stand from prone through crouch to stand, needing **2.0 studs** clear above the head; if blocked, stay down. The current repo body is blocky R15: use the same `HipHeight` change and keep its knees straight until R6 is the rig.

## 4. Controls on a phone

- **Climb:** hold the left thumb stick forward into a wall; keep holding to climb; release to stop and drop. One thumb, no new button; climb takes the stick over from sprint.
- **Crouch and prone:** no control exists today. Cheapest one-thumb control: one small **CROUCH** hold button (tap once crouch, tap again prone, tap again stand). That is a new HUD control, so **Boofy, not us**; we only read `HG_Stance` (`stand`, `crouch`, `prone`) and apply the movement and pose numbers above.

## 5. What must not change

- Walk **18**, sprint **26**, the 29/0.53 burst, the locked turn, the double jump 6-frame tuck, camera roll, the wind, the stamina bar (`client/SprintBar.luau`, `client/SprintStamina.luau` per `STATE`; not in this repo yet) and Boofy's files (`HudLayout`, `HudButtons`, `BagClient`, `HudClient`, `GuidanceHud`, `WalletHud`, `Shop`, `FieldBag`, `HudNotices`) stay as they are.
- Climb and crouch drain only through the stamina hooks: climb 1.25x sprint (6.4 s full), crouch 0.5x (16 s full), prone 0.75x (10.7 s full); at zero stand at walk 18; refill 0.6 s pause + 6.0 s. No new ScreenGui, part, sound or asset; no input lock; no camera roll or pitch.

## 6. Proof

- Frame 1 climb: from behind at **720 x 1280**, character at the top of a 6.0-stud wall mid-mantle; print `climb_speed=10`, `climb_height=6.0`, `climb_time=0.85`, `HG_Stance=climb`.
- Frame 2 crouch: from behind at **720 x 1280**, character 3.2 studs tall; print `crouch_height=3.2`, `HipHeight=0.2`, `crouch_speed=10`, `camera_height=2.8`.
- Frame 3 prone: from behind at **720 x 1280**, character 1.0 stud tall; print `prone_height=1.0`, `HipHeight=0.1`, `prone_speed=6`, `camera_height=1.6`.
- Print `HG_Stance` (`climb`, `crouch`, `prone`), camera roll 0, third person on, and clean Output.
