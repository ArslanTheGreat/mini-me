# CONTROLS - one thumb on a phone

Spec only. No game code. Phone-first: every move works with one thumb at a time.
## 1. Every move
| move | input today | phone input | exists? |
| --- | --- | --- | --- |
| Walk | WASD / left stick | left stick | yes |
| Sprint | Shift; phone stick at edge 0.4 s | hold-forward 0.4 s (decided) | yes |
| Sprint burst | starts on the sprint edge | holds stick at edge | yes (v666) |
| Jump | Space / jump button | tap jump | yes |
| Double jump | tap jump again in air | tap jump again | yes (v651) |
| Jump tuck | same as double jump | same | yes (v660) |
| Pickaxe swing | click, F, pad X, tap world | tap rock or world (decided) | yes (one hit per click; 3-swing pattern) |
| Climb | none | hold stick into wall; takes over from sprint | no (plan #10) |
| Crouch | C cycles stand -> crouch -> prone -> stand | small hold; none exists, Boofy HUD list | yes desktop (C; stock R6 pose `60af8a8`; R6 only) |
| Prone | same C cycle | same small hold; waits on crouch | yes desktop (C; stock R6 pose `60af8a8`; R6 only) |
| Parkour vault | none | run into low wall | no (plan #9) |
| Ultimates | tap UltimateBar / V | tap the bar | 3 of 6; Verdant first (plan #12) |
## 1a. Keys landed in rounds 2 and 3 (2026-12-15 23:18 to 2026-12-16 01:03 UTC)

- **G** switches quality HIGH/LOW in `QualityClient`; it is the only G owner in `src`, and the
  handler ignores keys while a text box is focused.
- **K** opens and closes the girl gear panel in `GearPanel` (moved off G in round 2); the handler
  also ignores a focused text box.
- **R** rotates the party in `GirlCardsClient` (moved off Q in round 3), with a focused-text-box
  guard.
- **Q** is the loose-core `TakePrompt` key in `PhysicalMining` only.
- **Right click and gamepad Y** are the only `HG_Use` bindings in `ToolInput`; Q was removed from
  `HG_Use` in round 2.
- **C** cycles stand -> crouch -> prone -> stand in `PlayerMoves`; `60af8a8` makes the stock R6
  body visibly pose for crouch and prone. The owner's Play report on 2026-12-16 confirms R6 crouch
  and prone show; R6 is the only player rig. The R6-only guard keeps the R6 `RootJoint`/hips route
  and rejects any non-R6 rig.
- **R6-only avatar and swing (`373db14`, `cb4c835`):** the beta place build ships a
  real R6 `StarterCharacter` (`src/world/StarterCharacter.rbxmx`, seven parts, linked R6 `Motor6D`
  joints) and sets `StarterPlayer.LoadCharacterAppearance = false`, so the first frame is already
  R6. `BlockyBody` starts early from `UltimateBoot`, hooks every spawn and respawn, copies the
  player's shirt, pants, skin, torso and accessories onto the R6 body with `Humanoid:ApplyDescription`,
  and swaps any loaded non-R6 body for stock R6 with `CreateHumanoidModelFromDescription(...,
  Enum.HumanoidRigType.R6)`. `PickaxeSwing` writes the R6 `Right Shoulder` Motor6D in the render
  step; the R15 player paths are removed from the pickaxe grip (`Right Arm`), `PickaxeMotorChain`
  and `PickaxeIK` (disabled R6-only stubs), `RigPart`, `MovePoseRunner` (`Motor6D` only) and
  `MineLife` (`Right Arm`). `test_r6_only_rig.py`, `test_blocky_body.py`, `test_pickaxe_ik.py`,
  `test_pickaxe_motor_chain.py` and `test_pickaxe_retime.py` guard it.
- **R6-only body state (2026-12-16 02:53 UTC):** the real R6 `StarterCharacter`,
  `StarterPlayer.LoadCharacterAppearance = false`, `BlockyBody` watcher/fallback and R6-only stance
  and pickaxe swing are now in the repo. The mashup dressing (`HG_Collar`, `HG_Hair`, fixed colours)
  is not in this repo copy and must not be added. **Owner-Play faults found at 02:48 UTC:** legs
  lifting into the torso from `MovePoseRunner.luau` `C0` writes, the yellow swing trail in
  `MineLifeClient.luau` `swingArm` and `PickaxeJuiceClient.luau`, and the pickaxe not swinging in
  live play (`PickaxeSwing.luau` / `MineLifeClient.luau`). They are fixed in the repo as of
  03:16 UTC; see the bullet below.
- **Owner-Play fixes (03:16 UTC):** `BlockyBody` stays stock R6 with only the player's
  `HumanoidDescription` look and no dressing. The yellow swing trail is gone from `MineLifeClient`
  and `PickaxeJuiceClient` (no `SwingTrail`, `HG_TrailA`, `HG_TrailB`, `HG_Slash` or aura parts and
  no leftover attachments). `MovePoseRunner` and `MovePose` write no Hip, Shoulder or RootJoint C0 or
  Transform; the stock R6 `Animate` walk and run clips drive the limbs, and only turn, step lift,
  walk reverse, FOV and attributes remain. The pickaxe click path now forward-declares
  `startPatternLoop, stopPatternLoop` before `startStrike` (the old order threw a nil-global error before
  `PickaxeSwing.play`), and any left click with the pickaxe plays one R6 right-arm swing. Clicks repeat
  straight down, left diagonal, right diagonal, then straight down again; the pattern resets after about
  1 s with no click, on respawn and on re-equip. No Studio here; the PC chat does the frame-by-frame Play
  check.
- **Final QC (round 20, `6dc44bf3`):** no key changed after round 3. PhotoHelper now exposes
  `_G.HG_SHOT` and `_G.HG_CAM_RELEASE`; it adds no on-screen button. The only failing UI contract
  row is the read-only `HudButtons` 11 px font.
- **R6 rebuild audit round 1 (03:37 UTC, `977be23`):** `BlockyBody.swap`/`swapBody` refuse a stale character before and after the yielding description lookup and model build; `MoveFeel.r6Shoulders` reads the R6 `Left Shoulder`/`Right Shoulder` `Motor6D` joints directly and drops `MovePose.bind`/`MovePose.baseC0`; `PlayerMoves` clears `HG_Stance` to stand and `HG_Climb` to false at the top of `CharacterAdded` before the 0.6 s settle, so a fresh R6 body is not posed crouched. `MoveFeel` still writes the sprint shoulder `C0` at lines 57,60,179,182,185 (arms only); the PC chat still does the Play check of sprint arms and respawn stance.
- **R6 rebuild audit round 2 (03:52 UTC, `e2ba773`):** `MovePoseRunner.detach` destroys and clears its `HG_Turn` `AlignOrientation` and `Attachment`; `easeFov` uses real dt with a 1/60 fallback; `attachWithRetry` stops on a removed or replaced character; `FootIK.luau` is R6-only (Torso + Left Leg/Right Leg + Left Hip/Right Hip) and stops cleanly on partial failure; `HGFootIK.luau` is retired to a print/return with no frame loop and no hip `C0`/`C1` write. `FootIK` stays unwired until the PC Play check. No R6 acceptance row is passed here.
- **R6 rebuild audit round 3 (04:03 UTC, `329f2c7`):** `MineLifeClient` tool `Activated` calls `swing()` only when `ToolId == "pickaxe"`; `PickaxeSwing` uses one global `Players.PlayerRemoving` hook, `release` does nothing with no active state, and `forget`/`stop` release cleanly; `PickaxeClient` tracks `equippedChar` per tool for detach and guards its delayed fit with `tool.Parent == char`, `char.Parent` and `player.Character == char` plus one `pendingFit` flag. `PickaxeSwing` still restores its pre-existing shoulder `C0` base and sets `Transform` at lines 153/155/287; no trail, aura, fake block or R15 path. No R6 acceptance row is passed here.
- **R6 rebuild audit round 4 (04:08 UTC, `0c107c6`):** `StarterCharacter.rbxmx` carries the stock R6 C0/C1 rotations on all six `Motor6D` joints and the stock outer hip offsets; names, links and other rest translations are unchanged. `test_r6_audit_round4.py` guards the joint frames and rest meeting. No R6 acceptance row is passed here.
- **R6 rebuild audit round 5 (04:16 UTC, `4dc0e64`):** `FootIK` refuses dead start, stops its heartbeat and cleans up on `Health <= 0` before stepping, and follows `foot.CFrame` during fade-out; it stays unwired. `StancePoseRunner` runs at Character + 11 after `PickaxeSwing` + 10 and publishes stand after restoring on death; `test_stance_pose.py` requires priority > 10. The allowed R6 stance `C0` writes are unchanged. No R6 acceptance row is passed here.
- **R6 rebuild audit round 6 (04:24 UTC, `9516ca8`):** `Pickaxe.gripOffset` defaults to `R6_HAND_OFFSET` when no arm is passed; build/fit/grip publish `GripC0`/`GripC1`, fit reads the equipped `Right Arm` and updates an existing `HGGrip` C0/C1; `ToolOwn` delayed grip requires the same character; `Locomotion` drops the dead Animator loop and returns true when ready. Player client and read-only HUD files have no R15 part names. No R6 acceptance row is passed here.
- **PC Play swing fix (04:32 UTC, `970bd20`):** `PickaxeSwing.playR6` drives `Right Shoulder.C0` from the rest C0 base with a torso-frame rotation around the shoulder pivot and keeps `Transform` at `CFrame.identity`; release restores the rest C0 and identity. Row 7 stays open until a new Play proof. No R6 acceptance row is passed here.
- **R6 rebuild audit round 7 (04:40 UTC, `b532360`):** `Pickaxe.grip` requires `tool.Parent == character`, `ToolOwn.sync` only grips an equipped tool, and `Pickaxe.ungrip` clears `HGGrip` on `Right Arm` from the single `Unequipped` hook. `test_first_two_minutes_audit` still expects the old sync grip and fails in the full suite. No R6 acceptance row is passed here.
- **R6 rebuild audit round 8 (04:48 UTC, `f52a938`):** `StancePoseRunner.applyPose` pins `Neck.C0` with `pivotRotate` and sets `Neck.Transform = CFrame.identity` on every stance, including prone with `neckPitch` 0; stand restores the base. No R6 acceptance row is passed here.
- **R6 rebuild audit round 9 (04:56 UTC, `ae6dc65`):** `FootIK.step` casts from the foot's X/Z at hip height straight down `Vector3.new(0, -1, 0) * FootIK.RAY`; `FootIK` stays unwired. No R6 acceptance row is passed here.
- **R6 rebuild audit round 10 (05:04 UTC, `58a4cea`):** `Pickaxe.build` publishes `record.gap` and `Pickaxe.cooldown` reads the tier record; `PhysicalMining.TOOL` covers all eight `Config.economy.toolSwingGap` rows and `MineLifeClient` clamps to `PickaxeTiers.MAX_TIER`; contact stays frame 7 through the R6 C0 writer. No R6 acceptance row is passed here.
- **R6 rebuild audit round 11 (05:12 UTC, `c0b5389`):** `Pickaxe` fallback head welds at the far -X end of the shaft away from the R6 fist at +X, matching the placed mesh. No R6 acceptance row is passed here.
- **R6 rebuild audit round 12 (05:20 UTC, `549f006`):** `FootIK` latches a planted foot on flat ground while weight > 0 and never plants while airborne or in a non-grounded state; `FootIK` stays unwired. No R6 acceptance row is passed here.
- **R6 rebuild audit round 13 (05:28 UTC, `7c29585`):** `PlayerMoves` computes `sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0` and passes `SPRINT_SPEED` 26 into `Parkour.step` only when ready, otherwise `WALK_SPEED` 18, so an exhausted bar cannot unlock speed-gated Parkour rules; one call site and the 8.0 s drain, 0.6 s pause and 6.0 s refill stay. `test_r6_audit_round13.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 14 (05:36 UTC, `0e00785`):** `ToolOwn.retireExtra` calls `Pickaxe.ungrip(child, player.Character)` for a retired pickaxe before reparenting it, and `Pickaxe.ungrip` clears `GripKind` when it destroys the matching `HGGrip` on `Right Arm`; other tools' joints stay. `test_r6_audit_round14.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 15 (05:44 UTC, `accd749`):** `PickaxeSwing.attach` keeps the first rest anchor, and `playR6` releases prior active state and restores the equip rest shoulder `C0` before capturing `shoulderBaseC0`, so a re-trigger or re-equip starts from rest; release restores rest `C0` and identity `Transform`. `test_r6_audit_round15.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 16 (05:52 UTC, `792184c`):** `PlayerMoves` keeps a crouch or prone request made during the 0.6 s respawn settle (`preserveStanceOnSettle`) and ignores a stale settle callback; round 16 also fixes the two stale test files. `test_r6_audit_round16.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 17 (06:00 UTC, `c71c615`):** `FootIK.step` lifts the ray start to `to.Y + FootIK.STEP_UP` when the root is lower, so a crouched or prone foot still samples the next stair tread. `test_r6_audit_round17.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 18 (06:08 UTC, `0dc7489`):** `TalkBox` ties the saved walk speed to its `savedHumanoid`, closes on a body change instead of freezing the new rig, and clears the saved speed on `CharacterRemoving` so a respawn never restores the old life's walk speed. `test_r6_audit_round18.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 19 (06:16 UTC, `3398d9b`):** `MovePoseRunner.turn` eases the published heading and `HG_HeadingAngle` over 0.12 s along the short arc across the ±180 wrap, so a sharp direction change does not snap to the raw stick sector. `test_r6_audit_round19.py` 3 pass. No R6 acceptance row is passed here.
- **R6 rebuild audit round 20 (06:24 UTC, `849d4d4`):** `PickaxeSwing.release` re-reads the live humanoid `Sit`, `PlatformStand`, `WalkSpeed` and `JumpPower` before restoring them, so a stance change made during a swing keeps its walk speed. `test_r6_audit_round20.py` 3 pass. No R6 acceptance row is passed here.
- **Upright R6 pickaxe grip (2026-12-16 09:35 UTC):** `Pickaxe.luau` no longer uses the old R15 `HAND_TO_HANDLE` frame or the 45-degree `GRIP_TILT_DEG`. The grip now comes from the R6 `Right Arm` 1 x 2 x 1 frame: offset -0.82 from the arm centre (`-R6_ARM_SIZE.Y / 2 + R6_HAND_INSET`), handle along the arm's Y axis, head above the fist, butt below the hand, head tips along the arm's Z axis, and an 8-degree out / 12-degree forward lean. `GripC0`/`GripC1` stay published by build, fit and grip; `test_pickaxe_upright_grip` pins the direction and the three-swing pattern compatibility (one hit per click; contact frame 7, no trail). No Studio or Play proof yet.
- **Respawn/re-equip guard and one hit per click (03:29 UTC; pattern rule):** `PickaxeJuiceClient` and
  `MineLifeClient` have no trail or aura builder in any respawn or tool re-bind path;
  `test_pickaxe_juice` fails if one returns. One click plays one full R6 swing and never chains into a
  second hit; `PickaxeClip` picks straight down, left diagonal, right diagonal, then straight down
  again, ignores extra taps during a swing, and resets after about 1 s with no click. `MineLifeClient`
  resets the pattern and stops its loop on respawn (`CharacterAdded`) and on tool `Unequipped` and
  `Equipped`, so the first click after a respawn or re-equip is straight down; `test_pickaxe_combo`
  guards it. PC Play check still pending.

- **Repo-desk check of the upright R6 pickaxe grip (2026-12-16 09:55 UTC, `5945e65`):** the old R15 `HAND_TO_HANDLE` frame is gone; `Pickaxe.luau` builds the grip from the R6 Right Arm 1 x 2 x 1 frame with the handle along the arm, head above the fist, butt just below the hand, and an 8-degree out / 12-degree forward lean. Focused grip/swing/rig tests 29 pass; stale `test_pickaxe_assets.py` grip literal updated to the new R6 basis (test only, no game code); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1658 tests in 87.252s with only the 8 known baseline failures and 4 skips. Status: fix awaiting one real Play look; NOT proven in Play, and no acceptance row is newly passed. No game code; Boofy's 13 read-only files untouched.

## 2. The one-thumb rule
- No move may need two touches at once. One move is one hold, one tap or one auto trigger.
- **Conflict:** sprint + jump + climb on one thumb. Sprint is hold-forward, climb is hold-forward into a wall, and jump is the other thumb; climb takes over the stick, never asks for a second touch.
- Jump and double jump are taps, never holds. Vault is auto; ultimates are a tap on the bar.
## 3. Buttons today (read only; Boofy owns them)
| button | where | mark |
| --- | --- | --- |
| BAG | SnipeHud bottom row | keep; board stays in bag |
| GEMS | SnipeHud row, bound in HudButtons | keep |
| PARTY | SnipeHud row | SOON; disabled in HudButtons |
| MAP | SnipeHud row | SOON; disabled in HudButtons |
| SHOP | SnipeHud row, bound in HudButtons | keep |
| SET | SnipeHud row | keep; settings |
| CLOSE | HudButtons panels | keep |
| TOOLS | HudButtons / BAG panel | keep |
| GEMS, SHOP, TOOLS rows | HudButtons panels | keep (dynamic labels) |
- No button says SWING or SPRINT. SWING, SPRINT and BOARD are already gone.
## 4. Cheapest phone solutions, in order
1. **Hold-to-sprint:** stick edge 0.4 s, already in PlayerMoves. Risk: stick drift starts sprint.
2. **Tap the rock to swing:** tap world already swings. Risk: a camera drag or HUD tap can miss.
3. **Auto-climb when pressed against a wall:** hold forward, no button. Risk: accidental grabs; keep the 3.0-stud ray and 10° check tight.
## 5. Decided by Master
- No new buttons. No on-screen SWING, SPRINT or BOARD. Pickaxe swings on any tap; hold-forward 0.4 s sprints; board stays in BAG.
- Climb takes over the stick when pressed into a wall.
- Crouch has no control today. A small CROUCH hold is on Boofy's HUD list, not ours; prone waits on it too.
## 6. What we do not change
- No new HUD work by us. No change to locked movement: walk 18, sprint 26, turn, jump and tuck stay.
## 7. Blocky look and HudButtons note (2026-12-16 10:48 UTC)
- **R6 blocky look (`2420d4c`):** `src/shared/BlockyLook.luau` holds the flat public catalog pair, Shirt `122826810369690` (Basic Black Jacket with White T-Shirt, classic Shirt type 11) and Pants `8844410314` (Black Pants White Shoes, classic Pants type 12), replacing `4047884046` and `398633812` (`b1c3e115`); `BlockyBody` puts them on the stock R6 body on every spawn and respawn with a `MarketplaceService:GetProductInfo` product-type check and a per-slot fallback to the player's own clothes. `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` explains it. Landed in code and bike-shed-free; still NOT Play-verified for the look, and `captures/blocky-look/` is absent from this repo and origin. The Studio StarterCharacter trap and exact Studio steps are in `docs/BLOCKY-BODY.md`; real Play proof of the re-applied R6 rig goes to `captures/r6-reapply/`. No movement, stance or input change; walk 18, sprint 26, turn, jump and tuck stay.
- **HudButtons (`c7094e3`, landed `89de7fb`):** Boofy raised the three 11 px `TextSize` lines (177, 415, 598) in his own read-only `HudButtons.luau` to 12 px through his bundle build patch; `test_ui_contract` passes (2 tests) and this desk did not touch the file.
