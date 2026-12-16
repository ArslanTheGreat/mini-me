# WHERE WE ARE - 2026-12-15

Day page with the detail: `docs/day/2026-12-15.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: 1269 tests in this repo is the real one.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.

**Merge rule (Master): newest base wins per area; nothing is ever removed; Boofy's map and HUD work is kept as it is; our four items (wind sides, core chance, footsteps, stamina) go on top as separate scripts that do not overlap his files.**

**Version fact:** BETA saved **v683** at 21:01 UTC, confirmed 21:38 UTC (four `HG_Cast` townsfolk restored); published stays **v681** at 19:01 UTC. An old window that reports v674 is stale.

## Live: BETA saved v683, published v681

- BETA **v683** was saved at 21:01 UTC and confirmed at 21:38 UTC. The four `HG_Cast` townsfolk (Sela Rook, Bram Oakes, Mira Vell, Tarn Ash) are restored from the v674 backup. Published stays **v681** at 19:01 UTC; v683 is not published. An old window that reports v674 is stale.
- Earlier: Boofy's v672 fixed the `UltimateBar` overlap; v674 gave all 28 placeholder girls real card art; v678 went live at 17:11 UTC.
- Boofy's map and HUD work is kept as it is; our four items go on top as separate scripts that do not overlap his files.
- Walk.
- Sprint.
- Walk backward with the walk clip played in reverse.
- Sidestep left and right.
- Foot dust on steps and landings.
- Swing the pickaxe at real seams.
- Break seams bare-handed: 4 hits, 5 Shards.
- The lean at v651 (walk 5, sprint 26) and mid-turn bank 7.6; the correction pass moves the lean to the clip's forward, gradual numbers.
- Sprint burst at speed 29 (burst 0.53).
- Heavier sprint wind: 32 streaks, speed 42-58, life 0.42-0.58 s, +4° FOV push that eases back.
- New landing mark: 5.34-stud indentation ring plus 16 pooled Slate chunks, 8 thrown per landing, all anchored, non-colliding, no query, faded to zero.
- Sprint arm overlay: extra 23-26° of shoulder swing, walk near baseline.
- Double jump: `HG_Jumps == 2`; v660 adds the 6-frame 65° hip tuck.
- Landing crater at v651: pool of 4 parts, never a hole; a 20-stud drop made crater 2, a normal hop made none. The correction pass must make it visible from the chase camera on the dark floor.
- Stair step lift of 0.18 studs. It hides foot clipping on steps; it does not read as a foot plant.
- Shop reads the pickaxe ladder: Stone Pickaxe 250 Shards + 20 Glimmer, cap 8; a real purchase took tier 1 to 2.
- Boofy's v650 HUD restored into nine scripts (`HudLayout`, `Shop`, `Outfitters`, `HudNotices`, `FieldBag`, `BagClient`, `HudClient`, `HudButtons`, `VillageSnipeHud`), each byte-identical to the v650 copy; no ours-after-v650 change, nothing to merge.
- maybe: ores pay fragments.

## Saved: BETA v683, published v681

- BETA **v683** is the newest saved version (21:01 UTC, confirmed 21:38 UTC); published stays **v681** at 19:01 UTC. The old open window that reported 674 is stale.
- The map sweep is Boofy's; his three v678 removals are recorded in `plans/MAP-SWEEP-BETA.md` and our verdicts are on `BOARD-BOOFY.md`.
- `Guidance` and `Config` were probable Master live edits, held un-synced pending his word.

## Open and confirmed

- `BlockyBody.luau` and the beta place build now follow Master's stock R6 rule: `StarterPlayer` ships a real R6 `StarterCharacter` (`src/world/StarterCharacter.rbxmx`) with `LoadCharacterAppearance = false`, and `BlockyBody` is the watcher/fallback that copies the player's look and swaps any loaded non-R6 body for stock R6. Resolved 2026-12-16 02:53 UTC.
- **BETA doors (closed 21:34 UTC):** not saved objects; the server builds them at runtime in `Workspace.HG_TravelDoors` at `(4022, 0.6, 802)` -> `107283362385679` and `(4022, 0.6, 816)` -> `86033568702773`, each with a `TravelPrompt`; v681 is fine.
- **FieldBag.luau:171 (confirmed 21:34 UTC):** the SHOP price row currently hides Glimmer and the `short` gate ignores Glimmer; the fix is Boofy's and `FieldBag` stays his.
- **Config `pick_up` row (confirmed 21:34 UTC):** our repo row in `src/shared/Config.luau` reads `PickaxeLadder.row(2)` = Stone Pickaxe, 250 Shards, 20 Glimmer, and Boofy agrees it matches the ladder.
- We push onto the open window as Master said, adding without removing anything, including Boofy's map and HUD work.
- The repo/place check last read 133 of 135 scripts; no newer check here.

## Built, waiting for the push

- Our four built-but-unpushed items (wind sides, core chance, footsteps, stamina) go on top of the open window as separate scripts that do not overlap Boofy's files. Wind sides are coded and proven once in Play but not saved; core chance (one core in three breaks; average 59.83 -> 23.28 Shards a seam), footsteps and stamina are built in our files.

## Specs ready for the next pass

The order is in `plans/STATE-2026-12-14.md` under `Tomorrow`.

1. Restore v650 (`plans/RESTORE-V650.md`) - done; Boofy's HUD kept as it is.
2. Wind sides (`plans/WIND-SIDES.md`) - built, not saved; goes on top as a separate script.
3. Core chance, one in three (`plans/CORE-CHANCE.md`) - ours now.
4. Footsteps (`plans/FOOTSTEPS.md`) - ours now.
5. Stamina (`plans/STAMINA.md`) - ours now.
6. Pickaxe three-hit combo and the pick label clamp (`plans/PICKAXE-VFX-BUILD.md`) - ours now.
7. First 30 seconds and first reward (`plans/FIRST-30-SECONDS.md`, `plans/FIRST-REWARD.md`) - ours now.
8. First minute (`plans/FIRST-MINUTE.md`) - ours now.
9. Parkour vault (`plans/PARKOUR-WIRING.md`) - ours now.
10. Climbing (`plans/CLIMB-CROUCH.md`) - ours now.
11. Crouch and prone (`plans/CLIMB-CROUCH.md`) - ours now.
12. Ultimates, Verdant first (`plans/ULTIMATES.md`) - ours now.
13. Geometry sweep, BETA only (`plans/GEOMETRY-SWEEP.md`, `plans/MAP-SWEEP-BETA.md`) - Boofy owns the list and removals; Master's word already given (Boofy 18:02 note); no deletes by us.
14. The ranked list below - unchanged; items 3-5 need Master's publish for a real save test.

## Known reds and skips (expected)

- **Backward-walk skip** (`test_backward_walk.BackwardWalk.test_the_real_code_handles_a_backward_vector`): `baseline/movement-v635` holds 0 of 6 files, so the test says the snapshot is missing and skips the v635 comparison.
- **Core-chance red** (`test_core_chance.CoreChanceGuard.test_the_real_tree_reads_core_chance_and_guaranteed_core`): `PhysicalMining.popCore` still drops a core on every break and never reads `Config.coreChance` or `guaranteedCore`; commit `b89cefd` must land in the repo. The test pins the real Config at one in three. The place needs the same check.

## Decided

- Master said "do what u think" on the economy: core chance switches to 1/3 (Fix A); step 1 pays 250 Shards + 20 Glimmer; daily base is 70 Shards plus a +10/day streak bonus capped +40.

## Waiting on Master

- Unpark chibis, card art or the mine, or send the new card images.
- Send the draw-call and triangle numbers from one minute with the phone performance overlay.
- Say publish, publish a test place, then say go for the rejoin save proof.


## 03:16 UTC - four owner-Play faults fixed in repo

- **BlockyBody:** stock R6 at stock Roblox sizes with only the player's `HumanoidDescription` look.
  The repo copy already had no `COLOURS` paint, `HG_Collar`, `HG_Hair` or welded fake blocks; the
  tests now refuse any dressing and any other `src` file that paints or resizes a rig part. The swap
  fallback and the `[BlockyBody]` log lines stay.
- **Yellow trail:** `SwingTrail` and its pool are gone from `MineLifeClient.swingArm`; `HG_TrailA`,
  `HG_TrailB`, `HG_Slash`, the aura and their builders/cleanup are gone from `PickaxeJuiceClient`.
- **Legs through torso:** `MovePoseRunner` and `MovePose` write no Hip, Shoulder or RootJoint C0 or
  Transform. The stock R6 `Animate` walk and run clips drive the limbs; turn, step lift, walk
  reverse, FOV and attributes remain.
- **Pickaxe never swings:** `startStrike` called `startComboLoop()`/`stopComboLoop()` before those
  local functions existed, so the click threw a nil-global error before `PickaxeSwing.play`. They
  are now forward-declared before `startStrike`; the client `hasPickaxe` gate is gone; any left click
  with the pickaxe plays the 3-hit R6 right-arm swing.
- **Follow-up faults fixed (03:29 UTC):** no trail or aura can return on respawn or tool re-bind;
  `test_pickaxe_juice` guards every respawn/re-bind block in `PickaxeJuiceClient` and
  `MineLifeClient`. One click now runs strikes 1 -> 2 -> 3 on its own on the R6 right arm, extra taps
  are ignored, and the chain resets on respawn and on tool `Unequipped` so the next click after a
  respawn or re-equip still plays all three strikes; `test_pickaxe_combo` covers it.
- **Checks here:** focused suite passes (`test_blocky_body`, `test_pickaxe_juice`,
  `test_pickaxe_combo`, `test_pickaxe_assets`, `test_pickaxe_grip_swing`, `test_pickaxe_ik`,
  `test_pickaxe_motor_chain`, `test_pickaxe_retime`, `test_move_pose`, `test_move_pose_runner`,
  `test_movement_upgrade`, `test_round17_audit`, `test_backward_walk`, `test_baseline`,
  `test_locomotion_owner`, `test_mine_light`, `test_bare_hands`, `test_r6_only_rig`,
  `test_all_luau_parse`, `test_project_tree`, `test_place_contract`); beta `rojo build` passes;
  `maintain.py --check --tests 1518`, `day_page.py --check` and `queue_check.py` pass. Full discovery
  here still has pre-existing unrelated reds (missing DejaVu fonts for `test_card_render`, stale
  proof hashes, crater guard, clip-spec, module contract, read-only `HudButtons` 11 px).
- **Not verified here:** no Studio and no Play run. The PC chat does the frame-by-frame Play check.

## 03:37 UTC - R6 rebuild audit round 1 of 20

- **Findings:** BlockyBody could apply the look or swap a stale character after the yielding user-description lookup; MoveFeel called the removed MovePose.bind and MovePose.baseC0 on every bind; PlayerMoves left the old HG_Stance crouch or prone on the new body for 0.6 s after respawn.
- **Fixed:** BlockyBody.swap and swapBody now check player.Parent, character.Parent and player.Character before and after the yielding lookup and model build, destroy a stale description or model and never replace a newer body; MoveFeel finds the R6 Left Shoulder and Right Shoulder Motor6D joints directly and captures their C0 bases with no R15 or MovePose.bind path; PlayerMoves clears HG_Stance to stand and HG_Climb to false at the top of CharacterAdded before the 0.6 s settle
- **Checks:** test_r6_audit_round1 3 pass; focused test_blocky_body, test_move_pose, test_move_pose_runner, test_movement_upgrade, test_c_stance_key, test_stance_pose, test_pickaxe_grip_swing and test_baseline pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1521, day_page.py --check and queue_check.py pass
- **New problems:** MoveFeel still has its existing sprint shoulder C0 write; the PC Play proof must confirm sprint arms and the respawn stance; round 2 audits MovePoseRunner, StancePoseRunner and FootIK
- **Not verified here:** no Studio or Play run; rounds 4 to 20 wait for the PC Play proof.

## 03:52 UTC - R6 rebuild audit round 2 of 20

- **Findings:** MovePoseRunner.detach leaked its HG_Turn AlignOrientation and Attachment on every respawn; easeFov eased with a fixed 1/60 step instead of real dt; attachWithRetry could retry a removed or replaced character for 3 s; FootIK still named R15 legs and left partial targets and controls when start failed mid-loop; HGFootIK still wrote hip Motor6D C0/C1 from dead flags.
- **Fixed:** MovePoseRunner detach destroys and clears the turn alignment and attachment; easeFov and its tick call take real dt with a 1/60 fallback; attachWithRetry stops when the character is unparented or player.Character changed; FootIK is R6-only (Torso + Left Leg/Right Leg + Left Hip/Right Hip), refuses a non-R6 Humanoid, registers state before the leg loop and calls FootIK.stop on partial failure; HGFootIK is retired with no frame loop and no joint write; `docs/FOOT-IK.md` updated.
- **Checks:** test_r6_audit_round2 4 pass; focused test_move_pose_runner, test_round10_audit, test_move_pose, test_movement_upgrade, test_foot_ik and test_baseline pass; baseline.py verify OK (locked turn, walkReverse, RigidityEnabled and walk clip hashes unchanged); test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1525, day_page.py --check and queue_check.py pass.
- **New problems:** FootIK is still unwired and needs a real Play check when wired; StancePoseRunner still restores stock transforms and sprint shoulder look; round 3 audits Pickaxe* and MineLife*.
- **Not verified here:** no Studio or Play run; rounds 4 to 20 wait for the PC Play proof.

## 04:03 UTC - R6 rebuild audit round 3 of 20

- **Findings:** MineLifeClient hookTool bound Activated -> swing() for every Tool, so clicking a non-pickaxe tool swung; its combo comment still said the chain loops 1 -> 2 -> 3 -> 1; PickaxeSwing connected Players.PlayerRemoving once per player (leak), release reset a humanoid even with no active swing, forget dropped active state without restoring the pose, and stop skipped release; PickaxeClient Unequipped detached player.Character instead of the equipped character, and its delayed fit only checked tool.Parent.
- **Fixed:** MineLifeClient Activated calls swing() only when ToolId == "pickaxe" and the combo comment matches the auto-chain 1 -> 2 -> 3; PickaxeSwing has one global PlayerRemoving hook, release is a no-op with no active state, forget/stop call release before clearing; PickaxeClient tracks equippedChar per tool for detach and guards its delayed fit with tool.Parent == char and char.Parent and player.Character == char plus one pendingFit flag; `StarterCharacter` and the 13 read-only HUD files were checked and needed no change. PickaxeJuice onCorePop retry is bounded to one delayed pass.
- **Checks:** test_r6_audit_round3 4 pass; focused 120 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1529, day_page.py --check and queue_check.py pass.
- **New problems:** PickaxeSwing release still restores its pre-existing shoulder C0 base (not re-added); no new trail, aura, fake block or R15 path; PC Play proof still gates rounds 4 to 20.
- **Not verified here:** no Studio or Play run.

## 04:08 UTC - R6 rebuild audit round 4 of 20

- **Findings:** `StarterCharacter.rbxmx` had identity C0/C1 rotations on all six R6 Motor6D joints; stock R6 needs `Angles(-pi/2, 0, pi)` on RootJoint/Neck, `Angles(0, -pi/2, 0)` on left limbs and `Angles(0, pi/2, 0)` on right limbs. The hips also used leg-centre offsets instead of stock outer hip offsets.
- **Fixed:** All six joints now carry the stock rotation matrices on C0 and C1, with Left Hip C0 `(-1,-1,0)` / C1 `(-0.5,1,0)` and Right Hip C0 `(1,-1,0)` / C1 `(0.5,1,0)`; names, links and other rest translations are unchanged; new `scripts/test/test_r6_audit_round4.py`.
- **Checks:** test_r6_audit_round4 3 pass; focused test_blocky_body, test_r6_only_rig and test_stance_pose pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1532, day_page.py --check and queue_check.py pass.
- **New problems:** the stance writer relies on the stock joint frames; PC Play proof still gates the visual stance and grip result.
- **Not verified here:** no Studio or Play run.

## 04:16 UTC - R6 rebuild audit round 5 of 20

- **Findings:** `FootIK` kept its heartbeat and IKControls alive on a dead Humanoid, started on `Health <= 0`, and on fade-out held the old stair target instead of following the foot; `StancePoseRunner` used `Character + 10`, the same priority as `PickaxeSwing` (+10), and restored the pose on death without publishing stand attributes.
- **Fixed:** `FootIK.start` refuses dead, the heartbeat stops before stepping on `Health <= 0`, and the fade-out branch tracks `foot.CFrame`; `StancePoseRunner` runs at `Character + 11` and publishes stand after restoring on death; new `scripts/test/test_r6_audit_round5.py`; `test_stance_pose.py` now requires priority > 10.
- **Checks:** test_r6_audit_round5 4 pass; focused test_foot_ik, test_stance_pose, test_r6_only_rig, test_r6_audit_round2 and test_round10_audit pass (27 total); test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1536, day_page.py --check and queue_check.py pass.
- **New problems:** FootIK is still unwired; the stance writer still uses the allowed R6 stance C0 writes; the PC Play proof remains separate.
- **Not verified here:** no Studio or Play run.

## 04:24 UTC - R6 rebuild audit round 6 of 20

- **Findings:** Pickaxe build/fit used `gripFrames(handle)` without a hand, so `GripC0`/`GripC1` had the arm-centre zero offset instead of the R6 `-0.82` hand offset; `Pickaxe.grip` did not refresh attributes and fit did not update an existing HGGrip after scaling; ToolOwn delayed grip only checked `tool.Parent` and could grip a new respawn arm; Locomotion called `Animator:GetPlayingAnimationTracks()` unguarded and always returned false.
- **Fixed:** `Pickaxe.gripOffset` defaults to `R6_HAND_OFFSET` when no arm is passed; build/fit/grip publish the grip attributes; fit uses the equipped `Right Arm` and updates an existing HGGrip; ToolOwn delayed grip checks the captured char and player.Character after 0.3 s; Locomotion removes the dead Animator block and returns true when ready; player client and read-only HUD files have no R15 part names.
- **Checks:** test_r6_audit_round6 4 pass; focused 107 tests pass (1 skip); baseline.py verify OK; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1540, day_page.py --check and queue_check.py pass.
- **New problems:** non-player creatures/NPC still use their own R15 rigs (out of scope); no trail, aura, fake block, new limb C0 write or R15 player path; the PC Play proof remains separate.
- **Not verified here:** no Studio or Play run.

## 04:32 UTC - PC Play pickaxe swing fix

- **Findings:** PC Play showed the swing was invisible because `PickaxeSwing` wrote `Right Shoulder.Transform`, which the R6 Animator overwrites.
- **Fixed:** `PickaxeSwing.playR6` writes `Right Shoulder.C0` with the rest C0 as the pivot base and rotation in the torso frame; `Transform` stays `CFrame.identity` in the render callback and on release; new `scripts/test/test_r6_swing_c0.py` and updated old writer tests.
- **Checks:** test_r6_swing_c0 3 pass; focused pickaxe/rig/ik/juice suite 86 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1543, day_page.py --check and queue_check.py pass.
- **New problems:** the pump needs the PC Play frames rechecked; audit rounds 7 to 9 continue.
- **Not verified here:** no Studio or Play run.

## 04:40 UTC - R6 rebuild audit round 7 of 20

- **Findings:** `Pickaxe.grip` installed HGGrip while the tool was still in the Backpack (`ToolOwn.sync` called it for every pickaxe), and HGGrip stayed on `Right Arm` after unequip.
- **Fixed:** `Pickaxe.grip` requires `tool.Parent == character`; `ToolOwn.sync` only grips an equipped tool; new `Pickaxe.ungrip` destroys the matching HGGrip and `ToolOwn` calls it from one `Unequipped` hook with the captured character; new `scripts/test/test_r6_audit_round7.py`.
- **Checks:** test_r6_audit_round7 4 pass; focused 74 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1547, day_page.py --check and queue_check.py pass.
- **New problems:** the R6 HGGrip lifecycle still needs Play proof; no trail, aura, fake block, new limb C0 write or R15 path; HUD/input R15 part scan found no player part assumptions.
- **Not verified here:** no Studio or Play run.

## 04:48 UTC - R6 rebuild audit round 8 of 20

- **Findings:** `StancePoseRunner.applyPose` skipped `Neck` whenever `row.neckPitch` was 0 (prone), so the Animator could nod the head over the flat torso.
- **Fixed:** `applyPose` pins `Neck.C0` with `pivotRotate` (0 for prone), sets `Neck.Transform = CFrame.identity`, and records `wrote.neck` so stand restores base C0 and identity; new `scripts/test/test_r6_audit_round8.py`.
- **Checks:** test_r6_audit_round8 3 pass; focused 16 tests pass (2 skips); test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1550, day_page.py --check and queue_check.py pass.
- **New problems:** the stance neck pin still needs PC Play stance frames; no new joint beyond the allowed R6 stance writer, no R15 path.
- **Not verified here:** no Studio or Play run.

## 04:56 UTC - R6 rebuild audit round 9 of 20

- **Findings:** `FootIK` cast its ray from `HumanoidRootPart` through the foot and past it; with R6 legs offset 0.5 studs, the ray hit ground ahead of the foot, so slope and stair samples were wrong by more than the flat tolerance.
- **Fixed:** `FootIK.step` casts straight down from `Vector3.new(to.X, from.Y, to.Z)` with `Vector3.new(0, -1, 0) * length`; new `scripts/test/test_r6_audit_round9.py` guards the source and slope/stair geometry; `docs/FOOT-IK.md` updated.
- **Checks:** test_r6_audit_round9 3 pass; focused 21 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1553, day_page.py --check and queue_check.py pass.
- **New problems:** FootIK is still unwired and needs PC Play on a slope and stair; no C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:04 UTC - R6 rebuild audit round 10 of 20

- **Findings:** `Pickaxe.build` and `Pickaxe.cooldown` returned the 0.900 s base gap, `PhysicalMining` built only five `TOOL` rows and clamped `BETA_Pick` to 5, and `MineLifeClient` clamped to 5, so tiers 6 to 8 never used their shorter gaps.
- **Fixed:** `Pickaxe.build` publishes `record.gap`, `Pickaxe.cooldown` reads the tier record, `PhysicalMining` builds `TOOL` from all eight `Config.economy.toolSwingGap` entries and clamps to `#TOOL`, `MineLifeClient` clamps to `PickaxeTiers.MAX_TIER`; new `scripts/test/test_r6_audit_round10.py`.
- **Checks:** test_r6_audit_round10 3 pass; focused 70 tests pass (4 skips); test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1556, day_page.py --check and queue_check.py pass.
- **New problems:** the eight gaps still need a Play swing to prove the server accepts each tier's cadence; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:12 UTC - R6 rebuild audit round 11 of 20

- **Findings:** `fallbackHead` welded the fallback head at `+Size.X/2 - 0.22`, the +X end where C1 puts the R6 fist, so the head sat in the hand; the placed mesh has its head at -X.
- **Fixed:** `fallbackHead` welds at `-handle.Size.X / 2 + 0.22` on the far -X end; `gripFrames` and the R6 hand offset stay unchanged; new `scripts/test/test_r6_audit_round11.py`.
- **Checks:** test_r6_audit_round11 3 pass; focused 64 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1559, day_page.py --check and queue_check.py pass.
- **New problems:** the fallback path needs a Play run with ToolMeshes absent to see the head end; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:20 UTC - R6 rebuild audit round 12 of 20

- **Findings:** `FootIK` planned from the IK-adjusted foot, so on the next frame `plan` read flat and released the plant, then re-engaged, causing flicker on slopes and stairs; it also engaged feet while airborne.
- **Fixed:** added `FootIK.airborne` and `FootIK.planted`; a grounded foot with weight > 0 stays at ground + sole when plan reads flat; Jumping, Freefall, Climbing, Swimming and Dead never plant; zero-cost flat at weight 0 is unchanged; new `scripts/test/test_r6_audit_round12.py`; `docs/FOOT-IK.md` updated.
- **Checks:** test_r6_audit_round12 3 pass; focused 24 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1562, day_page.py --check and queue_check.py pass.
- **New problems:** FootIK is still unwired and the planted latch needs PC Play on a slope and stair; no C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:28 UTC - R6 rebuild audit round 13 of 20

- **Findings:** `PlayerMoves` passed `SPRINT_SPEED` 26 to `Parkour.step` whenever sprint was requested, even when `SprintStamina` had exhausted the bar and forced walk 18, so speed-gated rules such as wallrun could open at forced walk speed.
- **Fixed:** `sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0` now gates the Parkour input speed; sprint speed is passed only when ready, otherwise walk speed 18; one `Parkour.step` call, one `WalkSpeed` writer and the drain, pause and refill numbers stay; new `scripts/test/test_r6_audit_round13.py`.
- **Checks:** test_r6_audit_round13 3 pass; focused 18 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1565, day_page.py --check and queue_check.py pass.
- **New problems:** the forced walk still needs PC Play to see the speed change at the empty bar; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.


## 05:36 UTC - R6 rebuild audit round 14 of 20

- **Findings:** `ToolOwn.retireExtra` reparented an equipped pickaxe to `ServerStorage` without clearing its `HGGrip` Motor6D, so a tier change or resync left `Right Arm` welded to the retired `Handle`; `Pickaxe.ungrip` also left `GripKind` set after destroying the joint.
- **Fixed:** `retireExtra` calls `Pickaxe.ungrip(child, player.Character)` for a pickaxe before reparenting; `Pickaxe.ungrip` clears `GripKind` on the matching joint; retirement still keeps the tool and other tools' joints stay alone; new `scripts/test/test_r6_audit_round14.py`.
- **Checks:** test_r6_audit_round14 3 pass; focused 62 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1568, day_page.py --check and queue_check.py pass.
- **New problems:** a tier change while equipped still needs PC Play to see the old handle leave the hand cleanly; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:44 UTC - R6 rebuild audit round 15 of 20

- **Findings:** `PickaxeSwing.playR6` ignored the equip rest anchor and captured `shoulder.C0` live; `attach` overwrote `anchors[character]` on every equip or refresh, so a re-triggered or re-equipped swing could build on the posed shoulder C0 and leave the R6 arm bent after release.
- **Fixed:** `playR6` releases any prior active state and writes the equip rest anchor back onto `Right Shoulder` before the pinned `shoulderBaseC0` capture; `attach` keeps the first rest anchor only; release restores `shoulderBaseC0` and sets `Transform` identity; the stance writer still never writes the shoulder; new `scripts/test/test_r6_audit_round15.py`.
- **Checks:** test_r6_audit_round15 3 pass; focused 23 tests pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1571, day_page.py --check and queue_check.py pass.
- **New problems:** a rapid re-trigger still needs PC Play or a held proof frame to see the arm stay straight; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 05:52 UTC - R6 rebuild audit round 16 of 20

- **Findings:** `PlayerMoves` called `requestStance("stand")` in `resetSpawn()` 0.6 s after spawn and cleared Parkour and the stance fields, so a C press for crouch or prone during the spawn settle was forced back to stand; a stale settle callback could also run against a newer character.
- **Fixed:** `resetSpawn()` now reads `preserveStanceOnSettle` set before the 0.6 s wait; preserving settles reset sprint and stamina transient state only and skip the stance request reset, `Parkour.clear`, the stance field clears, stand `writeParkour` and the walk-speed write; the delayed reset returns if `player.Character ~= character`; immediate spawn clear and startup stand reset stay. The stale desk tests `test_r6_audit_round3` and `test_first_two_minutes_audit` are fixed in the same round; new `scripts/test/test_r6_audit_round16.py`.
- **Checks:** test_r6_audit_round16 3 pass; test_r6_audit_round3 4 pass; test_first_two_minutes_audit 7 pass; focused 38 tests pass; `test_all_luau_parse` 140 files 0 syntax errors; beta rojo build passes; maintain.py --check --tests 1574, day_page.py --check and queue_check.py pass.
- **New problems:** the respawn C press and stance pose still need PC Play with one respawn; movement pose on sharp direction changes remains for a later round; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 06:00 UTC - R6 rebuild audit round 17 of 20

- **Findings:** `FootIK.step` cast from `root.Position.Y`; a crouched or prone R6 root can sit below the next stair tread (prone rootY 0.7 against a 1.14 rise), so the ray began below the tread, sampled the lower floor and `plan` read flat instead of lifting the foot.
- **Fixed:** before the origin is built, `if to.Y + FootIK.STEP_UP > from.Y` raises the ray start to `Vector3.new(from.X, to.Y + FootIK.STEP_UP, from.Z)`; the origin remains `Vector3.new(to.X, from.Y, to.Z)` straight down under the foot, the standing root is unchanged and the 6 stud ray still reaches the floor; new `scripts/test/test_r6_audit_round17.py`.
- **Checks:** test_r6_audit_round17 3 pass; focused 17 tests pass; `test_all_luau_parse` 140 files 0 syntax errors; beta rojo build passes; `baseline.py verify` OK; maintain.py --check --tests 1577, day_page.py --check and queue_check.py pass.
- **New problems:** FootIK is still unwired and the stair lift at crouch and prone needs PC Play when wired; movement pose on sharp direction changes remains for a later round; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 06:08 UTC - R6 rebuild audit round 18 of 20

- **Findings:** `TalkBox` close, more and catcher buttons and `watch` touch the player `Humanoid.WalkSpeed` at 0 while the box is open; `savedWalk` was not tied to a humanoid and there was no `CharacterRemoving` cleanup, so a respawn with the box open left `watch` freezing the new rig and closing restored the old life's speed to the new humanoid.
- **Fixed:** `TalkBox` tracks `savedHumanoid` beside `savedWalk`; `giveWalkBack` restores only when the saved humanoid is the current parented humanoid and clears both; `watch` closes the box when the humanoid changed instead of freezing the new rig; `CharacterRemoving` clears saved walk/humanoid and hides a visible box; same-body stop and restore and the four button exits stay; new `scripts/test/test_r6_audit_round18.py`.
- **Checks:** test_r6_audit_round18 3 pass; test_talk_box 10 pass; test_one_play_driver 10 pass; focused 23 tests pass; `test_all_luau_parse` 140 files 0 syntax errors; beta rojo build passes; `baseline.py verify` OK; maintain.py --check --tests 1580, day_page.py --check and queue_check.py pass. `test_ui_contract` still has its pre-existing failure in read-only `HudButtons.luau` 11 px text, unchanged by this round.
- **New problems:** the talk box across one respawn needs PC Play to see the new body keep its own walk speed; movement pose on sharp direction changes remains for round 19 or 20; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 06:16 UTC - R6 rebuild audit round 19 of 20

- **Findings:** `MovePoseRunner.turn` eased the direction phase offsets over 0.12 s into `runner.dir`, but nothing read `runner.dir`; it published `runner.heading` and `HG_HeadingAngle` from the raw stick angle, so a sharp reversal snapped forward to back and 0 to 180 on frame one while the body turn and yaw eased.
- **Fixed:** `turn` now eases a signed heading over 0.12 s with `MovePose.shortest` across the ±180 wrap, derives `runner.heading` and `runner.headingAngle` from the blend, seeds it on the first moving frame and resets to forward on stop; the `runner.dir` blend and guarded baseline lines are kept. New `scripts/test/test_r6_audit_round19.py`.
- **Checks:** test_r6_audit_round19 3 pass; test_move_pose_runner 11, test_backward_walk 9 and test_move_pose 31 pass; focused 54 tests pass; `test_all_luau_parse` 140 files 0 syntax errors; beta rojo build passes; `baseline.py verify` OK; maintain.py --check --tests 1583, day_page.py --check and queue_check.py pass.
- **New problems:** the eased heading on a sharp reversal needs PC Play to see; stance and swing interaction remains for round 20; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 06:24 UTC - R6 rebuild audit round 20 of 20

- **Findings:** `PickaxeSwing.release` restored `WalkSpeed`, `JumpPower`, `Sit` and `PlatformStand` captured at swing start, but the swing writes none of those fields; a crouch or stand during the swing changes `WalkSpeed` through PlayerMoves, and release overwrote it with the stale snapshot.
- **Fixed:** `release` now re-reads all four fields from the live humanoid before restoring them, so a stance change during the swing keeps its speed and state; the restore lines, `CameraOffset` reset, shoulder restore and single guarded WalkSpeed write stay, and the swing still writes no new speed. New `scripts/test/test_r6_audit_round20.py`.
- **Checks:** test_r6_audit_round20 3 pass; test_pickaxe_assets 40, test_pickaxe_grip_swing 6, test_r6_swing_c0 3, test_r6_audit_round3 4, test_r6_audit_round15 3 and test_stance_pose 5 pass; focused 64 tests pass; `test_all_luau_parse` 140 files 0 syntax errors; beta rojo build passes; `baseline.py verify` OK; maintain.py --check --tests 1586, day_page.py --check and queue_check.py pass.
- **New problems:** a stance change during a swing needs PC Play to see the held speed after release; the R6 hand offset is arm-local and stays at the hand in stance; final QC follows; no trail, aura, fake block, limb C0 write or R15 path.
- **Not verified here:** no Studio or Play run.

## 06:32 UTC - R6 rebuild audit final QC

- **Player path in one pass:** 356 tests across 50 files, 0 failures, 1 skipped.
- **Whole suite:** `Ran 1584 tests in 79.286s`, `FAILED (failures=18, errors=1, skipped=8)` in this VM; missing DejaVu fonts makes `test_card_render` 1 import error instead of 3 tests and causes the 2 count-mirror failures (1584 read vs 1586 mirror); all other reds are pre-existing and unrelated (clip_spec 4, crater_guard 1, module_contract 1, proof_contract 8 hash subtests, save_gap 1, read-only HudButtons 11 px). No player-path failure.
- **Checks:** `maintain.py --check --tests 1586`, `day_page.py --check`, `queue_check.py`, `tools/truth_check.py`, `baseline.py verify`, parse 140 files 0 syntax errors and beta rojo build pass.
- **Assessment:** the R6 rebuild is complete in source and tests (stock R6 body/joints, stock limb clips, eased heading, pickaxe HGGrip/swing/release cleanup, crouch/prone stance, respawn and TalkBox guards, no trail/aura/fake block/limb C0 write/R15 path, Boofy's 13 read-only files untouched) but not accepted in Play: six of ten acceptance rows pass, rows 3, 4, 9 and 10 wait on one real Play session with a respawn, FootIK is still unwired, and rounds 16/18/19/20 need Play looks. Full text in `docs/R6-REBUILD-AUDIT-20.md`.

## 06:40 UTC - R6 acceptance closed

- **Final Play session:** all ten `docs/R6-ACCEPTANCE.md` rows PASS and the R6 milestone is accepted. The PC chat re-pulled the frames at the exact contact times; swing rows pass before a respawn, after a respawn and after a re-equip, with the arm raised at each contact and the pickaxe in the right hand.
- **Proof:** `captures/r6-accept/final/proof.md` (reported by the PC chat; not in this workspace at this update).
- **Still open outside this gate:** FootIK remains unwired; the final acceptance session does not separately image the round 19 heading blend or the round 20 mid-swing stance speed. No game code changed in this correction.

## 06:48 UTC - Map-wide pass 2 round 1 of 20

- **Findings:** Whole-map pass over spawn, plaza, shops, travel doors, cave entrances and seams found live servers built the Studio crouch ceiling slab and three coloured parkour blocks (HG_TestPad, HG_TestSlab, HG_TestLedge, HG_TestBar, HG_TestWall) around (3990, 806), about 12 studs from the village spawn at (4000, 812); they were visible, collidable and separate from the real spawn floor.
- **Fixed:** ServerGuard.fixSpawns now builds the test pad, slab, ledge, bar and wall only inside an if RunService:IsStudio() gate; the live spawn levelling, HG_SpawnFloor plate, dead-line move and RespawnLocation pin stay outside the gate. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round1 3 pass; test_first_two_minutes_audit 7 pass; test_r6_only_rig 4 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Travel doors still show a false refusal on the first transient failure and race the 6 s settle timer against retries; round 2 inspects travel doors.
- **Not verified here:** no Studio or Play run.

## 06:56 UTC - Map-wide pass 2 round 2 of 20

- **Findings:** TravelDoors scheduled a 6 s settle refusal from succeed() with no attempt token, so a TeleportInitFailed retry (1 s, or 15 s when Flooded) left the old timer to mark the route refused and clear busy while the retry was still pending; TravelDoorsClient showed the final 'This route is not open yet.' line on the first transient failure even though the server was still retrying up to five times.
- **Fixed:** TravelDoors now keeps a per-player attempt token: succeed and finish ignore a stale token, TeleportInitFailed bumps the token and sets BETA_TravelState to trying before its delayed retry, and PlayerRemoving clears the token. TravelDoorsClient shows a pending retrying line while the state is not refused and shows the final wording only when BETA_TravelState becomes refused. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round2 3 pass; test_travel_doors 21 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Cave entrances and DeepWell: the portal pulse looks for parts that do not exist; round 3 inspects DeepWell.
- **Not verified here:** no Studio or Play run.

## 07:04 UTC - Map-wide pass 2 round 3 of 20

- **Findings:** DeepWell.pulse searched Portal step for a child named Face and the portal model for Ring and Well light, but buildPortal creates Portal face, a PortalGlow PointLight inside that face, Portal beam and sixteen Ring stone blocks. The 50-Shard pull-price pulse therefore set no attributes, lit nothing and warmed nothing; the player saw no cue where to walk.
- **Fixed:** DeepWell.pulse now reads Portal face, Portal beam and the PortalGlow light inside the face, finds every Ring stone block, stores PulseFrom/PulseTo on the face and beam, bumps both lights for 1.4 s, warms all sixteen ring stones for 0.7 s and restores each value if the instance still has a parent. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round3 3 pass; test_place_contract passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** SeamRush carried ore can overwrite WalkSpeed and survive a respawn; round 4 inspects SeamRush.
- **Not verified here:** no Studio or Play run.

## 07:12 UTC - Map-wide pass 2 round 4 of 20

- **Findings:** SeamRush snapshotted WalkSpeed when the heavy core was picked up and rewrote held.speed * 0.8 every 0.5 s, so crouch, stance and other WalkSpeed writers were overwritten; bank restored the stale pickup speed even if another system had changed it. carrier[player] stored no character, so after a respawn the loop kept slowing the new body and could bank the old core.
- **Fixed:** The carry record now stores character and the applied speed. bankCore restores base speed only when current speed still equals the applied carry speed and drops the core without reward if the character changed or the part is gone. The half-second loop clears the carry on a character change, missing root or missing part and no longer writes WalkSpeed. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round4 3 pass; test_seam_walk passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** MineLife health and last-hit state are not reset on respawn; round 5 inspects MineLife.
- **Not verified here:** no Studio or Play run.

## 07:20 UTC - Map-wide pass 2 round 5 of 20

- **Findings:** MineLife set Mine_Health to 100 only on PlayerAdded when the attribute was nil and never cleared lastHit on CharacterAdded. A player who respawned after a critter hit kept the old damaged health and the old hit timestamp, so regen stayed blocked by the old life and the health bar did not start a new life at full.
- **Fixed:** MineLife now has resetVitals(player): health back to MAX_HEALTH, Mine_LastHit to 0 and lastHit cleared. It runs for existing players, on PlayerAdded and on every CharacterAdded, and PlayerRemoving clears lastHit. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round5 3 pass; test_r6_only_rig 4 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** RusticShapes crown count treats pre-existing RusticForms canopy as bare; round 6 inspects RusticShapes.
- **Not verified here:** no Studio or Play run.

## 07:28 UTC - Map-wide pass 2 round 6 of 20

- **Findings:** RusticShapes runs after RusticForms, whose trees carry Canopy layer plates. crownSpots tested not crownAlreadyThere(...) together with the trunk and ground checks in one condition, so every spot whose tree already had a canopy fell into the else branch: HG_CrownCount stayed 0 and all covered trees were reported as bare spots, while the 'bare spots' log claimed they had no trunk or stood off the ground.
- **Fixed:** crownSpots now checks trunk, tip and ground first; when the tree is valid it builds a new crown only if crownAlreadyThere is false, then always counts the spot as crowned. Only a missing trunk or a trunk off the ground increments bare. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round6 3 pass; test_tree_canopy passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** DayCycle signature and drift omit several fields it writes; round 7 inspects DayCycle.
- **Not verified here:** no Studio or Play run.

## 07:36 UTC - Map-wide pass 2 round 7 of 20

- **Findings:** DayCycle wrote ColorShift_Bottom, ExposureCompensation and Atmosphere.Decay but signatureOf omitted them, so a held hour or tick could skip a needed write when only those channels changed. The drift repair checked only Brightness, ClockTime and Ambient.R, so another script overwriting the bottom shift, exposure, full ambient, fog or atmosphere values left the surface wrong until the next target change; a missing Atmosphere also stayed missing when the signature matched.
- **Fixed:** signatureOf now includes colourShiftBottom, atmosDecay and exposure. Drift now compares every channel the cycle writes: all ambient channels, outdoor ambient, both colour shifts, exposure, fog colour, atmosphere colour, decay, density and haze, and treats a missing Atmosphere as drift so it is rebuilt. Existing no-change and threshold pins stay intact. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round7 3 pass; test_day_cycle passes; test_lighting_writers passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** WorldMotion water-wash parts outlive a streamed-out source part; round 8 inspects WorldMotion.
- **Not verified here:** no Studio or Play run.

## 07:44 UTC - Map-wide pass 2 round 8 of 20

- **Findings:** WorldMotion added Wash and WashLine parts in the WaterWash folder for ReachStream and Jade spring pool parts, but stored no reference to the water part. When streaming removed the water, its wash quad and line stayed in workspace and stayed animated in the heartbeat for ever; a part that came back was skipped because its forged flag was still set.
- **Fixed:** addWashSurface stores source = d on each wash entry. Before drawing, the heartbeat prunes entries whose source is gone, destroys the orphan wash parts, clears forged[source] and removes the entry; live water keeps its wash. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round8 3 pass; test_round11_audit passes; test_round12_audit passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** TreeDepthClient adds to a nil tree base attribute; round 9 inspects TreeDepthClient.
- **Not verified here:** no Studio or Play run.

## 07:52 UTC - Map-wide pass 2 round 9 of 20

- **Findings:** TreeDepthClient's falling-leaf timer did near:GetAttribute('HG_TreeBase') + Vector3.new(0, 14, 0). Canopies that have no HG_TreeBase attribute (the fallback in canopyOver handles nil) hit an arithmetic error on a nil value every 0.55 s while the player stood under them, so no leaves fell and the Heartbeat tick errored.
- **Fixed:** The leaf timer now reads the base attribute into a local, checks typeof(base) == 'Vector3' before adding, falls back to near.Position + (0, 14, 0) when the canopy has no base, and to root.Position + (0, 12, 0) when there is no canopy. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round9 3 pass; test_round15_audit passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** GreatTreeRoute final stair has zero run and does not reach the lookout deck; round 10 inspects GreatTreeRoute.
- **Not verified here:** no Studio or Play run.

## 08:00 UTC - Map-wide pass 2 round 10 of 20

- **Findings:** GreatTreeRoute called flight(4160, 33.6, 4160, 40.2, 768, 3.2) for the last stair, but flight only steps along X. With dx=0 every step got a 0.2 stud X length and the same z=768, so the steps formed a vertical stack that touched neither the bridge end at z=770 nor the lookout deck edge at z=765.5. The climb stopped dead below the lookout.
- **Fixed:** Added stairZ(x, y0, z0, y1, z1, width), which steps along Z with the same 0.6 rise, walking depth and every-third-step handrails. Replaced the final call with stairZ(4160, 33.6, 770, 40.2, 765.2, 3.2), so twelve overlapping steps run from the bridge end to the deck edge. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round10 3 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Hoverboard parts are unanchored and only the deck is welded, and jump settings are not restored; round 11 inspects Hoverboard.
- **Not verified here:** no Studio or Play run.

## 08:08 UTC - Map-wide pass 2 round 11 of 20

- **Findings:** Hoverboard created nose, tail, rails, posts and gems as unanchored Massless parts in the model, but equip welded only the deck to the HumanoidRootPart, so every other part fell away or stayed behind when the board moved. Equip also forced UseJumpPower = true and JumpPower = 46, and unequip restored only WalkSpeed, leaving the owner with the board jump settings after dismount.
- **Fixed:** build now welds every BasePart except the deck to the deck with a WeldConstraint, while equip keeps its one deck-to-root weld. The riding record saves WalkSpeed, UseJumpPower and JumpPower, and unequip restores all three. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round11 3 pass; test_one_play_driver passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Landing.start adds a new Heartbeat connection per CharacterAdded without disconnecting the old one; round 12 inspects Landing.
- **Not verified here:** no Studio or Play run.

## 08:16 UTC - Map-wide pass 2 round 12 of 20

- **Findings:** Landing.start set state.connection to a new Heartbeat on every CharacterAdded without disconnecting the old Heartbeat, StateChanged or Died signals, so each respawn added another set of live listeners on old parts and states. The old death timer also reset state.dying and state.lastY by reference, so a 4 s timer from the previous life could clear the new life's death guard and the new life's falling state.
- **Fixed:** Landing now has detach() to disconnect the previous Heartbeat, StateChanged and Died connections before each new character watch, resets per-life state (character, lastY, falling, fallSpeed, dying, burst), sets state.character before WaitForChild and returns if the character changed while waiting. Each callback checks state.character == char, and Landing.died checks state.character == character and its delayed timer checks watched[player] == state and state.character == myChar. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round12 3 pass; test_landing 27 pass; test_radiant_dawn_hold passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** FallSave stuck state is not cleared on respawn or leave; round 13 inspects FallSave.
- **Not verified here:** no Studio or Play run.

## 08:24 UTC - Map-wide pass 2 round 13 of 20

- **Findings:** FallSave cleared last, cool and saves in forget, CharacterAdded and PlayerRemoving, but never cleared stuck[player], the two-rescues-in-ten-seconds counter that moves a player to safe ground. The old counter survived a respawn or a forget, so the next single fall could be treated as a repeated stuck rescue and teleport the player to a named spot; players already in the server when FallSave.start ran also got no CharacterAdded handler.
- **Fixed:** FallSave.forget now clears stuck[player], CharacterAdded clears stuck after its 1 s wait, and PlayerRemoving clears stuck. start watches existing players as well as new PlayerAdded players. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round13 3 pass; test_parkour passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Claim restores saved plots before it builds the plot table; round 14 inspects Claim.
- **Not verified here:** no Studio or Play run.

## 08:32 UTC - Map-wide pass 2 round 14 of 20

- **Findings:** Claim.start called Claim.restorePlots() before scanSpots and buildPlot filled the plots table. restorePlots loops over plots, so it saw an empty table every boot, read no plot keys from the store and restored 0 plots: saved owners never came back on a real server. A restart also left the old plots table in place, so plots could accumulate duplicates.
- **Fixed:** Claim.start now resets plots and byPlayer, builds every plot from scanSpots, then calls Claim.restorePlots() so saved owners, names and lastSeen values land on the built plots before players are handled. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round14 3 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Claim PlayerRemoving credits the full eight-hour cap into pending, letting a quick rejoin collect it; round 15 inspects Claim offline pending.
- **Not verified here:** no Studio or Play run.

## 08:40 UTC - Map-wide pass 2 round 15 of 20

- **Findings:** Claim's PlayerRemoving wrote the full eight-hour offline cap into plot.pending the moment a player left. A player who rejoined within 60 s skipped the elapsed-time recalculation in onPlayerAdded and could collect that full cap immediately; saving lastSeen was already there, so the leave credit was both wrong and unnecessary.
- **Fixed:** PlayerRemoving now saves the plot and records lastSeen only; it no longer adds to plot.pending or applies the cap. onPlayerAdded keeps computing the real elapsed time since lastSeen, caps it at eight hours, and credits only that amount when the player returns. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round15 3 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Guidance toggles the shared QuestPrompt from one player's state in multiplayer; round 16 inspects Guidance.
- **Not verified here:** no Studio or Play run.

## 08:48 UTC - Map-wide pass 2 round 16 of 20

- **Findings:** Guidance attached one shared set of Prompt parts and setPrompts(open) enabled or disabled all of them from one player's accepted flag. In multiplayer, when one player accepted a step the giver prompts closed for everyone still on an offer, and when one player finished a step the prompts were reopened even if another player had already accepted. Server PlayerRemoving also never refreshed them.
- **Fixed:** Guidance now computes prompt state from all connected players: canAccept(player) is true when that player has a step and has not accepted it, and setPrompts() enables the givers if any connected player can accept. advance, Guidance.accept, PlayerAdded, PlayerRemoving and the giver-build task all call setPrompts() with no single-player argument. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round16 3 pass; test_first_two_minutes_audit 7 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** MiningService is never started and spent seams never regrow; round 17 inspects MiningService.
- **Not verified here:** no Studio or Play run.

## 08:56 UTC - Map-wide pass 2 round 17 of 20

- **Findings:** MiningService.start and MiningService.regrow existed, but nothing in the server ever called either one. holder stayed nil, so regrow returned at once, and every seam set to Spent stayed spent for the whole session; the prompts were also never wired by this module. The starter rock and mine seams stayed dark after the first break.
- **Fixed:** MiningService.start is now idempotent, adopts BETA_Nodes, marks and wires any unwired prompt with HG_MinePrompt, and starts one server loop that calls regrow every second; regrow re-adopts the folder if it is missing or replaced. VillageCavern calls MiningService.start immediately after requiring the module and before it builds its seam prompts. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round17 3 pass; test_first_two_minutes_audit 7 pass; test_ore_grades passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** VillageReveal captures the current camera once at load and misses replaced cameras; round 18 inspects VillageReveal.
- **Not verified here:** no Studio or Play run.

## 09:04 UTC - Map-wide pass 2 round 18 of 20

- **Findings:** VillageReveal captured workspace.CurrentCamera once at load and connected its ViewportSize listener only if a camera already existed. On a client where CurrentCamera was nil at load, or after Roblox replaced the camera on respawn, no listener was attached and the card never resized. The fallback screen width was 1280, so cardWidth gave a 320 px card on a 320 px screen while the camera was missing.
- **Fixed:** cardWidth uses a 320 screen fallback, so the existing min(320, max(240, screen - 24)) rule gives 296 on a 320 screen. bindCamera tracks the bound camera, disconnects the old ViewportSize listener, connects to the new one, and updates card.Size; it runs at load and on workspace.CurrentCamera changes. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round18 3 pass; test_round3_audit passes; test_round4_audit passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Hoverboard leaves its board and riding state behind on respawn and leave; round 19 inspects Hoverboard cleanup.
- **Not verified here:** no Studio or Play run.

## 09:12 UTC - Map-wide pass 2 round 19 of 20

- **Findings:** Hoverboard cleared riding[player] on PlayerRemoving without destroying the model or weld, so the old board stayed in workspace. On respawn nothing cleared riding[player] either, so the old board stayed welded to the destroyed character and the owner got 'already riding' and could not equip again.
- **Fixed:** dropBoard clears riding[player], destroys the weld and model, and sets HG_Riding false. unequip restores speed and jump on the current humanoid then calls dropBoard. start watches each player's CharacterAdded to drop the board, calls dropBoard on PlayerRemoving, and watches each player once. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round19 3 pass; test_map_pass2_round11 passes; test_one_play_driver passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** SeamRush giveHeavyCore overwrites an existing carried core without banking or destroying the old part; round 20 inspects SeamRush heavy-core carry and closes pass 2.
- **Not verified here:** no Studio or Play run.

## 09:20 UTC - Map-wide pass 2 round 20 of 20

- **Findings:** SeamRush giveHeavyCore created a new RushCore and replaced carrier[player] without handling the old one. A second heavy core left the old part welded to the character with no bank and no destroy, captured the already-slowed WalkSpeed as its base, and slowed the player twice; banking then restored the slowed value.
- **Fixed:** giveHeavyCore now calls bankCore(player) when carrier[player] exists before creating the new core. bankCore is declared before giveHeavyCore. A valid old core is banked and its base walk speed restored, so the new core is 80% of the true base; a stale old core is destroyed without reward. No Boofy read-only file touched.
- **Checks:** test_map_pass2_round20 3 pass; test_map_pass2_round4 passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here. Pass 2 rounds 1 to 20 all have a fix, a test, docs and a push; final QC: all pass-2 round tests, 140-file parse, beta rojo build, baseline verify, maintain 1646, day_page, queue_check and map_audit_loop pass.
- **New problems:** Pass 2 is complete at 20 of 20. No further pass-2 round; Studio or Play proof for any pass-2 round stays open.
- **Not verified here:** no Studio or Play run.


## Upright R6 pickaxe grip (2026-12-16 09:35 UTC)

- **Roasted:** the pickaxe used the old R15 `HAND_TO_HANDLE` frame with a 45-degree tilt, so in the R6 Right Arm the handle lay across the chest and the head sat by the other hand.
- **Fixed:** `Pickaxe.luau` now derives the grip from the R6 Right Arm 1 x 2 x 1 frame: handle along the arm, head above the fist, butt just below the hand, slight 8-degree out and 12-degree forward lean. The swing still drives the R6 Right Shoulder `C0` through HGGrip, with three strikes and contact on frame 7.
- **Verified:** `test_pickaxe_upright_grip` 3, `test_pickaxe_grip_swing` 6, `test_r6_audit_round6` 4, `test_r6_audit_round11` 4, `test_r6_swing_c0` 3, `test_pickaxe_combo` 6, `test_r6_only_rig` 3 pass; parse 140 files 0 syntax errors; beta rojo build, `baseline.py verify` and `maintain.py --check --tests 1649` pass. No Studio or Play proof here.
- **Save lock:** Boofy handed the BETA save lock to Buffy for the repo sync and map audit. We are not saving and we are not publishing.
- **Repo-desk status:** focus tests for the grip and swing pass (29 tests), stale `test_pickaxe_assets.py` grip literal updated to the new R6 basis (test only), full suite ran 1658 tests in 87.252s with only the 8 known baseline failures and 4 skips; `test_all_luau_parse` reads 140 files with 0 syntax errors. This is a fix awaiting one real Play look, not proven in Play; no acceptance row is newly passed.


## 09:45 UTC - Map pass 3 round 1 of 3

- **Roasted:** Guidance.seamBroke incremented s.breaks for the starter rock and every seam, and haveOf used s.breaks for the five_seams step. A new player started BREAK FIVE SEAMS at 1 of 5 and finished after four real seams. The line also said 'Break one real seam with it.' while the title and goal said five.
- **Fixed:** Guidance now keeps stepBreaks, resets it to 0 when the chain enters five_seams, increments it only while five_seams is the current step, and haveOf reads stepBreaks for that step. The line reads 'Break five real seams with it.' The first rock and first reward 250 Shards + 20 Glimmer are unchanged. No Boofy read-only file touched.
- **Verified:** test_map_pass3_round1 3 pass; test_first_minute_guide 5 pass; test_first_two_minutes_audit 7 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Shops and the bag on a 320 px phone width; round 2 inspects ShopClient/FieldBag/BagClient layout and read-only HUD constraints.


## 09:55 UTC - Map pass 3 round 2 of 3

- **Roasted:** GearPanel drew its GIRL GEAR header 220 px wide from x 14, while the shared 100 px CLOSE button sits 6 px inside the right edge (x 190 at a 296 px panel on a 320 px phone), so the header ran 44 px under the button. screenWidth fell back to 1280 when CurrentCamera was nil and the panel captured the camera once, so a late or replaced camera left the panel at 352 px on a 320 px screen.
- **Fixed:** screenWidth now falls back to 320 so the panel is 296 px on a 320 px phone; bindCamera tracks the bound camera, disconnects the old ViewportSize connection, connects the new one and runs layout at load and on CurrentCamera changes; header width is max(80, w - 126), leaving a 6 px gap before CLOSE. Tabs, rows, FIT buttons and bottom buttons checked to fit inside 296 px. No Boofy read-only file touched.
- **Verified:** test_map_pass3_round2 3 pass; test_round3_audit passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Travel doors and the other two maps' entrances; round 3 inspects TravelDoors and the W02/W03 door and entrance setup.


## 10:01 UTC - Map pass 3 round 3 of 3

- **Roasted:** Each travel door's two rift blades were parented to RiftTurn with PrimaryPart = Blade1. Roblox Model:PivotTo uses PrimaryPart.CFrame as the model pivot, so the first tick set Blade1 to r.centre * Rz(angle), snapping the pair off the rim to the middle of the oval in BETA and in the Hollow Lanterns and Lost Meridian door pairs too. Pass 145 measured only the turn angle, so the offset slipped through.
- **Fixed:** TravelDoors now clears PrimaryPart and sets turn.WorldPivot = bandCentre, so PivotTo turns both blades around the middle of the oval and keeps them 180 degrees apart at 2.6 studs from the centre. Same builder serves all three places: two doors each in Wellmouth, Hollow Lanterns and Lost Meridian, and each map place still starts its own Script. No Boofy read-only file touched.
- **Verified:** test_map_pass3_round3 3 pass; test_travel_doors 21 pass; test_creature_mind 11 pass; test_place_contract 4 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Deferred area: mine seams and regrow timing; inspect Seams, MiningService regrow loop and SeamRush for the next pass.


## 10:09 UTC - Map pass 3 round 4 of 6

- **Roasted:** MiningService.regrow reset only its own per-player hit table and turned every part to 0.25 transparency, but PhysicalMining had left MineStr at 3, Stage BROKEN, a Cracks folder on the rock and PaidDust true. A regrown seam broke in one swing and paid no Shards, and its own pale face, glow, core and six shards were flattened. The fresh look was also not captured before the first chip hid a shard.
- **Fixed:** MiningService now remembers each seam's original part transparency, collision and colour before the first physical chip, via MiningService.remember called from PhysicalMining.strike before loseShard. Regrow clears MineStr, Stage, StageName and PaidDust, removes the old Cracks folder, then restores the remembered look. A regrown seam takes the full three hits and pays its Shards, guide count and drops again; timer remains each seam's Regrow value (timber 45, dark 75, vault 60, starter rock 5). No Boofy read-only file read or changed.
- **Verified:** test_map_pass3_round4 3 pass; test_map_pass2_round17 3 pass; test_starter_rock 7 pass; test_ore_grades 12 pass; test_first_two_minutes_audit 7 pass; test_bare_hands 4 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Shops and bag on a 320 px phone width; round 5 inspects the shop and bag layout paths outside Boofy's read-only files.


## 10:17 UTC - Map pass 3 round 5 of 6

- **Roasted:** GirlCardsClient built the bag's CARDS page filter row as seven 84 px buttons in one UIListLayout row inside a 296 px bar at 320 px wide: ALL, EMBER, TIDE and part of VERDANT were visible and the other three families sat off the right edge. The page also had no CLOSE button and its hint named [C] to close, but C now cycles stance in PlayerMoves, so on a phone the full-screen page covered the HUD and could not be closed.
- **Fixed:** GirlCardsClient now lays the filters out in a UIGridLayout sized to the screen: at 320 px seven filters wrap to two rows of 69 x 44 cells with 6 px gaps, all inside the 296 px page, and the scroll frame moves below the wrapped bar. A shared CloseButton sits at the page top right, Escape closes the page, the count and hint sit on their own row clear of the button, and the hint no longer names C. No C binding added; no Boofy read-only file read or changed.
- **Verified:** test_map_pass3_round5 3 pass; test_c_stance_key 5 pass; test_round4_audit 3 pass; test_hud_and_zones 14 pass; test_pickaxe_assets CardTest 3 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. test_ui_contract still fails on the known pre-existing 11 px HudButtons line owned by Boofy. No Studio or Play proof here.
- **New problems:** Creature behaviour near town; round 6 inspects CreatureLife, MineLife, CreatureIdle and the town approach without movement or stance tuning or look changes.


## 10:25 UTC - Map pass 3 round 6 of 6

- **Roasted:** The only creature near the town is the lion model named Mundane_Lion, and the owner/test account is also named Mundane_Lion. CreatureLife.belongsToPlayer and CreatureShells.ownedByPlayer both rejected a model when player.Name == model.Name, so in a real server with that player the real town lion was treated as the player's rig: it got no neck pivot, walk, flee, call or HG_ attributes, while every cave creature ran.
- **Fixed:** Both guards now use ownership only: Players:GetPlayerFromCharacter, Humanoid.Player and player.Character == model. A name match can no longer reject a creature; the player's own rig is still refused in collect, prepareRig and Shells.start. The town lion keeps its KINDS row (speed 6, range 16) and the same walk/flee/call loop. No player movement or stance work, no look or HumanoidDescription changes, no Boofy read-only file touched or read.
- **Verified:** test_map_pass3_round6 3 pass; test_creature_mind 11 pass; test_one_play_driver 10 pass; test_place_contract 4 pass; test_round12_audit 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Pass 3 complete at 6 of 6 rounds; next whole-map work should take real Studio/Play proof and check the town lion in Play with the Mundane_Lion account.

## 10:33 UTC - Map pass 3 round 7 of 9

- **Roasted:** TravelDoors sent { from = game.PlaceId, door = door.key } in TeleportOptions but neither map read its join data or placed the arriving character. Arrival depended entirely on each map's SpawnLocation: the surveyed Hollow Lanterns spawn at (0, 1.5, 10) sits on the return-pad side of the pair at z 4, behind the door faces and sign boards, and Lost Meridian's spawn at z 0 is only 4 studs from the pair. A player teleported from the village could arrive facing the wrong way, with the door key dropped.
- **Fixed:** TravelDoors now defines arrival = (0, 0.6, 0) and lookAt = (0, 0.6, 4) for Hollow Lanterns and Lost Meridian, reads Player:GetJoinData() TeleportData { from, door } and keeps it in BETA_ArrivalFrom and BETA_ArrivalDoor, and on every CharacterAdded in a map (and for players already present) raycasts the arrival floor, clears root velocity and places the HumanoidRootPart with CFrame.lookAt in front of both door faces, facing the pair. The village spawn is not moved, both maps keep their Wellmouth return door and cross-map door, and prompts and signs face the arriving player. No rig, stance or Boofy read-only file touched.
- **Verified:** test_map_pass3_round7 3 pass; test_travel_doors 21 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Guide prompts for a player who has played before; round 8 inspects Guidance state restore on rejoin without touching Boofy read-only GuidanceHud.

## 10:41 UTC - Map pass 3 round 8 of 9

- **Roasted:** Guidance kept the whole opening chain in a volatile state[player] table that PlayerRemoving set to nil; Save preserved unknown profile fields but Guidance never stored anything in them. A player who had played before came back to step 1 BREAK THE GLOWING ROCK with accepted=true and an empty awarded table, so the guide showed the starter rock again and could pay the first step 250 Shards and 20 Glimmer a second time. Old saves without a guide field had no way to skip steps they had already finished, and the shared quest giver prompt was closed because the fresh record was pre-accepted.
- **Fixed:** Guidance now stores a plain profile.guide snapshot (version, step, accepted, awarded, breaks, stepBreaks, taken, cut, bought, dark, earned, pulls, kills, lastDust, daily, sweepTier) and restores it in record on join, so Q_Step, Q_Title, Q_Prog, Q_State, Q_Beam and the quest prompt match the real step and paid steps stay paid. Accept, each step advance and each five-seams count save through Save.save. Old saves without profile.guide migrate from evidence only: tutorialDone or firstRunDone -> chain done; pick above 1 -> five_seams offered with steps 1 to 4 awarded; any wallet balance, core or met card beyond starter mica -> take_core offered with step 1 awarded; a brand new profile still starts at step 1 active. No Boofy read-only GuidanceHud, Save or HUD file touched.
- **Verified:** test_map_pass3_round8 3 pass; test_first_minute_guide 5 pass; test_first_two_minutes_audit 7 pass; test_map_pass2_round16 3 pass; test_map_pass3_round1 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Bag and wallet on the first spawn of a session; round 9 inspects Save.load, Wallet.push and server startup order without touching Boofy read-only BagClient or WalletHud.

## 10:49 UTC - Map pass 3 round 9 of 9

- **Roasted:** Save.load loaded the profile and set HG_SaveState only; it never published the counters the wallet HUD and bag read at spawn. Save.push ran only after a core or card change, Wallet.push ran only on Wallet.add or Wallet.spend, and DeepWell pushed only DW_Shards. A returning player joining a session spawned with W_Shards, W_Glimmer, W_Lumen, BETA_Shards, BETA_Cores and BETA_Pick unset, so the read-only WalletHud hid every currency and showed zero and the bag started with no core count or pick tier until the first transaction.
- **Fixed:** Save now has one pushProfile helper used by Save.load and Save.push, setting BETA_Cores, BETA_Shards, W_Shards, W_Glimmer, W_Lumen and BETA_Pick from the loaded profile. Wallet.push normalises the wallet and forwards to Save.push so one push keeps both read-only HUDs whole, and Wallet.start watches PlayerAdded and CharacterAdded and pushes for players already in the server. VillageCavern calls Wallet.start at the top of Cavern.start, before the build and before DeepWell or GirlCards start. No read-only WalletHud, BagClient or other Boofy file touched; no visual change.
- **Verified:** test_map_pass3_round9 3 pass; test_shop_pickaxe 5 pass; test_save_safety 14 pass; test_first_two_minutes_audit 7 pass; test_map_pass3_round8 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Pass 3 closed at 9 of 9 rounds on the repo side; rounds 7 to 9 still need real Studio or Play proof, and the known test_ui_contract red remains Boofy's read-only HudButtons 11 px line.

## 10:48 UTC - Blocky look, map pass 3 rounds 4 to 8, HudButtons 12 px

- **Blocky look (`b1c3e115`):** `BlockyLook.luau` holds two public Roblox catalog classic clothing IDs, Shirt `4047884046` (Guitar Tee with Black Jacket, classic Shirt type 11) and Pants `398633812` (Black Jeans with White Shoes, classic Pants type 12); `BlockyBody.luau` applies them to the player's own `HumanoidDescription` on the stock R6 body on every spawn and respawn, with a `MarketplaceService:GetProductInfo` product-type check and a per-slot fallback to the player's own clothes; no part is resized, repainted or welded and nothing is uploaded. `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` explains it. NOT Play-verified yet; the PC chat is doing a clean Studio sync and Play frames into `captures/blocky-look/` (not in this repo or origin yet). No game code changed by this desk.
- **Map pass 3 rounds 4 to 8 tests only:** rounds 4 to 6 landed at 10:09 to 10:25 UTC (`53d8829`, `6ced9b9`, `02d0d2f`), and rounds 7 and 8 also landed (`1f106dd`, `5c62e07`); `test_map_pass3_round4` to `round8` 15 pass. No Studio or Play proof and no `captures/map-audit-r6-close/round-NN/` proof folder; `docs/MAP-AUDIT-R6-CLOSE.md` round log stays NOT STARTED. Round 9 (`68ebef7`) also landed with tests only (`test_map_pass3_round9` 3 pass) and no proof folder; the round log stays NOT STARTED for it too.
- **HudButtons 12 px (`c7094e3`, landed `89de7fb`):** Boofy's read-only `HudButtons.luau` raised lines 177, 415 and 598 from 11 px to 12 px through his bundle build patch, and the patched file landed on `main` at `89de7fb`; this desk did not touch the file. `test_ui_contract` now passes (2 tests), so the 11 px font-size baseline red is clear from his side; the round 9 board line that says the 11 px red remains is stale.
- **Repo-desk top NEXT check (item 1):** `captures/r6-accept/final/proof.md`, `captures/r6-accept/final-proof.json`, `captures/blocky-look/` and `captures/map-audit-r6-close/` are all absent from this repo and origin, so the proof gaps stay open and the item stays blocked on the PC chat. Focused `test_blocky_look` 6 pass, map pass 3 rounds 4 to 9 tests 18 pass, `test_ui_contract` 2 pass, `test_all_luau_parse` 141 files 0 syntax errors; full suite ran 1682 tests (README/progress feed count mirror updated from 1679 to 1682, clearing the two count-mirror reds) with the 7 known baseline failures and 4 skips; `maintain.py --check --tests 1682`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass. No game code; Boofy's 13 read-only files untouched.

## 11:01 UTC - Map pass 3 round 10 of 12

- **Roasted:** Guidance.tick set s.bought = true once BETA_Pick reached 2, but advance() only moves a step when s.accepted is true. A player who bought the Stone Pickaxe in SHOP while step 4 buy_pick was still offered stayed at step 4 with 1 of 1 done and got no +25 Shards reward and no five_seams step until walking back to a giver to accept a step already finished. coreTaken and coreCut both set accepted in the same tick.
- **Fixed:** Guidance.tick now checks the current step after setting bought. When the step key is buy_pick and it is not accepted, tick sets accepted = true and stashes profile.guide so the existing advance pays the 25 Shards through DeepWell.addDust once, opens five_seams at 0 of 5 and saves the moved step. Saved guides already at step 4 with bought true and accepted false recover on the next tick. A player whose pick is still 1 is untouched. No read-only GuidanceHud or other Boofy file touched; no visual change.
- **Verified:** test_map_pass3_round10 3 pass; test_first_minute_guide 5 pass; test_first_two_minutes_audit 7 pass; test_shop_pickaxe 5 pass; test_map_pass3_round8 3 pass; test_map_pass3_round9 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Pickaxe upgrade tiers when a player changes pickaxe; round 11 inspects PhysicalMining power blows and PickaxeJuiceClient onImpact without touching read-only Shop, HudButtons or GuidanceHud.

## 11:09 UTC - Map pass 3 round 11 of 12

- **Roasted:** On a normal 4-hit seam PhysicalMining.strike adds the power blow for tier 2 and higher on the third hit, so MineStr goes 2 -> 3 -> 4 and clamps at 4. PickaxeJuiceClient.onImpact read the post-strike MineStr and called PickaxeJuice.hitPoints(pick, 4), whose rule is hits % 3 == 0. The third-hit power blow therefore showed 1 instead of a critical 2 on every 4-hit seam, and the fault appeared only after a player upgraded from the wood pick.
- **Fixed:** PhysicalMining.strike now records the points this strike took (1 normally, 2 on the tier 2 and higher third-hit power blow) and sets seam LastHitPoints before firing Impact, keeping MineStr and the hit clamp unchanged. PickaxeJuiceClient.onImpact still reads MineStr and Juice.hitPoints as the fallback, then uses a positive numeric LastHitPoints clamped to 1 or 2 for the float number and critical flag. The Impact remote signature, PickaxeJuice.hitPoints, the stock R6 grip and swing, and tool trail remain unchanged; the client writes no attribute.
- **Verified:** test_map_pass3_round11 3 pass; test_pickaxe_juice 17 pass; test_pickaxe_assets 40 pass; test_bare_hands 4 pass; test_first_two_minutes_audit 7 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** HUD hints and notices that pop while a phone player taps around; round 12 inspects VillageReveal and its toast filter without touching read-only HudNotices, HudButtons or GuidanceHud.

## 11:17 UTC - Map pass 3 round 12 of 12

- **Roasted:** VillageReveal opened the reveal card on any BETA_Toast whose text contained the substring core. The server sends such toasts for Took Tier 1 core (I), N cores in the bag when TAKE is tapped, Loose core: E cuts it, Q takes it when a player steps on a core, No cores to cut when CUT is tapped with an empty bag, The cut failed, your core is safe, and Cores are not kept in this place. The card popped during normal taps and walking, and non-drop text fell back to Tier 1 Grade I at the same time as the pickup hint.
- **Fixed:** VillageReveal now has an isDropToast guard that accepts only the anchored drop toast Found a Tier N core (Grade), and AttributeChanged calls show only when it matches. The show parser, toast token, hide path, width and camera follow stay unchanged. Take, loose-core, empty-bag and failed-cut messages no longer open the card, and no read-only HudNotices, BagClient or HUD file touched; no visual change.
- **Verified:** test_map_pass3_round12 3 pass; test_round2_audit 4 pass; test_round3_audit 4 pass; test_map_pass2_round18 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Pass 3 closed at 12 of 12 rounds on the repo side; rounds 10 to 12 still need real Studio or Play proof, and the known test_ui_contract red remains Boofy's read-only HudButtons line.

## 11:25 UTC - Map pass 3 round 13 of 15

- **Roasted:** Guidance.legacyKind checked tutorialDone/firstRunDone, then pick above 1, then wallet balances, and only then cores. The starter rock pays 255 Shards, so an old save with a core in the bag and that balance returned played from the wallet check before the cores check ran. migrate sent it to step 2 TAKE THE CORE with step 1 awarded. The player already had a core, but coreTaken only counts a new take and coreCut is ignored while the step is take_core, so the guide sent them back to take another core before they could cut the one they had.
- **Fixed:** Guidance.legacyKind now checks cores before wallet balances and returns took when the bag has a core. migrate handles took by setting the step to cut_core (step 3), accepted false, and awarding steps 1 and 2. A bought pick still wins and resumes at five_seams, tutorialDone/firstRunDone still finish the chain, a wallet-only old save still resumes at take_core, and a profile with profile.guide still restores that saved step unchanged. No read-only GuidanceHud or other Boofy file touched.
- **Verified:** test_map_pass3_round13 3 pass; test_first_minute_guide 5 pass; test_first_two_minutes_audit 7 pass; test_map_pass3_round8 3 pass; test_map_pass3_round10 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Wallet and Shards display after earning and spending in one session; round 14 inspects Wallet.ensure/push and DeepWellClient without touching read-only WalletHud or Shop.

## 11:33 UTC - Map pass 3 round 14 of 15

- **Roasted:** Wallet.push published W_Shards, W_Glimmer, W_Lumen and BETA_Shards but never DW_Shards, which DeepWellClient's Shards chip and balance label read. Cutting a core (PhysicalMining and CuttingHouse call Wallet.add) or buying in SHOP (Wallet.spend) left the Deep Well Shards chip at the old balance until a Deep Well action pushed it. Wallet.ensure also ran its legacy fallback whenever wallet.shards was 0, so after spending all Shards it read the old p.shards/p.dust mirror back into the wallet and bounced the balance up; the spend never reached 0 on any display.
- **Fixed:** Wallet.push now sets DW_Shards to wallet.shards with the other attributes, so one push updates WalletHud, HudClient, BETA_Shards and the Deep Well chip after any add or spend. Wallet.ensure only migrates a plain p.shards/p.dust legacy count when the profile had no wallet table, so a real wallet that spends down to 0 stays at 0. No read-only WalletHud, Shop or other Boofy file touched; no visual change.
- **Verified:** test_map_pass3_round14 3 pass; test_shop_pickaxe 5 pass; test_save_safety 14 pass; test_first_two_minutes_audit 7 pass; test_map_pass3_round9 3 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Portal doors' prompts on a phone at 320 px width; round 15 inspects TravelDoors and TravelDoorsClient without touching read-only HudButtons or HudNotices.

## 11:41 UTC - Map pass 3 round 15 of 15

- **Roasted:** TravelDoors left the travel prompt as Roblox's default ProximityPrompt with ObjectText HOLLOW LANTERNS or LOST MERIDIAN and ActionText Travel, with no phone width control. TravelDoorsClient's refusal/retry line used UDim2.fromScale(0.62, 0.09) and TextScaled true, which is 198 px wide at 320 px and shrinks the 40-character pending line below the 12 px minimum. On a 320 px phone the portal door prompt and its notice had no 44 px touch target or 12 px margin rule.
- **Fixed:** TravelDoorsClient now listens to ProximityPromptService PromptShown/PromptHidden for TravelPrompt, sets Style Custom, and draws its own 44 px TextButton with 16 px text, TextTruncate AtEnd, width min(340, max(160, screenWidth - 24)) which is 296 px at 320 px, and sends InputHoldBegin/InputHoldEnd on touch or mouse. The refusal/retry line uses the same width, 44 px height, 16 px wrapped text and follows CurrentCamera and ViewportSize changes. Server prompt text, distance, hold and line-of-sight stay unchanged. No read-only HudButtons, HudNotices or other Boofy file touched.
- **Verified:** test_map_pass3_round15 3 pass; test_travel_doors 21 pass; test_map_pass2_round2 3 pass; test_round2_audit 5 pass; test_round3_audit 5 pass; test_all_luau_parse 141 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here.
- **New problems:** Pass 3 closed at 15 of 15 rounds on the repo side; rounds 13 to 15 still need real Studio or Play proof, and the known test_ui_contract red remains Boofy's read-only HudButtons line.

- **Map pass 3 round 16 of 18 (11:49 UTC):** The buy guide now names 250 Shards + 20 Glimmer, and the Stone Pickaxe offer and buy spend both currencies. No Studio or Play proof here.

- **Map pass 3 round 17 of 18 (11:57 UTC):** GearPanel and Deep Well close and reopen now use Activated taps, and no beta client file uses MouseButton1Click. No Studio or Play proof here.

- **Map pass 3 round 18 of 18 (12:05 UTC):** Quest prompts after the first pickaxe purchase now close when the buyer leaves and reopen for the next offered player, without recreating a leaving player's guide state. No Studio or Play proof here.

## 11:48 UTC - Blocky look flat pair, Studio StarterCharacter trap, top NEXT Play proof

- **Blocky look (`2420d4c`):** `BlockyLook.luau` now holds the flat public catalog pair Shirt `122826810369690` (Basic Black Jacket with White T-Shirt) and Pants `8844410314` (Black Pants White Shoes), replacing Shirt `4047884046` and Pants `398633812` (`b1c3e115`). Recorded in `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` and `docs/BLOCKY-BODY.md` as landed in code and bike-shed-free; still NOT Play-verified for the look and `captures/blocky-look/` is absent from this repo and origin.
- **Known Studio trap:** a script sync does not install a Studio `StarterCharacter` model or set `StarterPlayer.LoadCharacterAppearance = false`, so the Studio place kept spawning the owner's R15 avatar even though `bf3381e` shipped the stock R6 rig (`src/world/StarterCharacter.rbxmx`, 7 parts) and the R6 acceptance proof passed. `docs/BLOCKY-BODY.md` records the exact Studio steps: put the R6 `StarterCharacter` under `StarterPlayer`, remove any old `StarterCharacter`, set `LoadCharacterAppearance = false`, then check in Play that `Humanoid.RigType` is `R6` and the body has 7 parts.
- **Boards and queue:** top NEXT in `plans/QUEUE-REPO.md` is real Play proof of the re-applied R6 rig (front, side, walk, one swing contact), frames kept in `captures/r6-reapply/`, plus the 20-round movement cycle on that rig; map pass 3 rounds 16 to 20 follows it (rounds 16 to 18 already landed with tests only in `04ebd0d`, `4adaa69`, `b99fb23`, so pass 3 is closed at 18 of 18 on the repo side and only proof remains). `captures/r6-accept/final/proof.md` and `final-proof.json` are still absent from this repo and origin and stay open; `captures/map-audit-r6-close/round-01/` exists and is BLOCKED (no frames), rounds 2 to 20 are NOT STARTED; map pass 3 rounds 10 to 18 landed with tests only (`3e315f5`, `b749bcd`, `f8e5442`, `25a4d6f`, `ebed2c8`, `349e00e`, `04ebd0d`, `4adaa69`, `b99fb23`) and pass 3 is closed at 18 of 18 on the repo side, with the round log still round 1 BLOCKED and rounds 2 to 20 NOT STARTED.
- **Verified:** no Studio or Play proof here; `tools/truth_check.py`, `queue_check.py` and `day_page.py --check` pass; full suite ran 1709 tests in 86.914s with 9 failures (7 known baseline plus 2 count-mirror reds) and 4 skips, then the README/progress feed count mirror was updated from 1706 to 1709 and `maintain.py --check --tests 1709` passes; no game code and Boofy's 13 read-only files untouched.
- **Map pass 3 round 19 of 20 (12:13 UTC):** Deep Well paid pull buttons now share an in-flight lock, so a fast second tap cannot send a second paid pull and spend Shards twice while the first reveal or summary is pending. No Studio or Play proof here.

- **Map pass 3 round 20 of 20 (12:21 UTC):** A player who respawns holding the pickaxe no longer sees a false No pickaxe equipped banner between the 0.6 s client watch and the 0.8 s server hand-back; the warning still appears after a 1.0 s settle window if the pickaxe is really missing. No Studio or Play proof here.

- **Map pass 3 close-out (12:24 UTC):** `docs/MAP-AUDIT-PASS3.md` now lists what all 20 rounds fixed, states that every round has test proof only with no Studio Play frame and no round is marked done, and lists the top five open faults for pass 4. `docs/MAP-AUDIT-R6-CLOSE.md`, queue and progress now say 20 of 20 on the repo side with tests only, not 18 of 18. No Studio or Play proof here.

## 12:34 UTC - R6 re-apply reported in PC Play, 0/45 grip tests, top NEXT

- **R6 re-apply Play result (PC-chat reported):** `StarterPlayer.LoadCharacterAppearance = false` confirmed; `StarterPlayer.StarterCharacter` is the stock R6 model (7 parts, 6 stock `Motor6D` joints). Play showed `Humanoid.RigType = R6`, 7 body parts, 0 R15 parts, stock sizes, jacket with white cuffs and black trousers with white shoes, and the pickaxe 76.9° flat before and 43.7° standing / 24.6° contact after with the 0° out / 45° forward grip copied from the accepted `bf3381e` basis. Frames are reported at `captures/r6-reapply/01-stand-front.jpg`, `02-stand-side.jpg`, `03-walk.jpg` and `06-swing-contact.jpg`; that folder is absent from this repo and origin, so this desk records the report without local frame verification. The place is an unsaved Edit state, not published. No Studio or Play run here.
- **Grip tests:** `scripts/test/test_pickaxe_upright_grip.py`, `test_pickaxe_grip_swing.py` and `test_pickaxe_assets.py` now assert the 0/45 basis, the standing head about 44° off vertical and the first swing contact head up-forward about 25° off vertical, computed from source constants so they fail if the basis stops matching. `Pickaxe.luau` at HEAD `73209eb` still reads 8/12, so the tests fail now (`test_pickaxe_upright_grip` 2 of 3, `test_pickaxe_grip_swing` 2 of 6, `test_pickaxe_assets` 1 of 40); no game code changed.
- **Queue and proof gaps:** top NEXT in `plans/QUEUE-REPO.md` is the 20-round movement cycle on the R6 rig with real Studio frames, then the remaining Play proof for map rounds; map pass 3 rounds 1 to 20 have tests only with no Studio Play frames, `captures/map-audit-r6-close/round-01/` is BLOCKED with no frames and rounds 2 to 20 are NOT STARTED. `captures/r6-accept/final/proof.md` and `final-proof.json` remain absent from this repo and origin.
- **Verified:** `tools/truth_check.py`, `queue_check.py` and `day_page.py --check` pass; no game code and Boofy's 13 read-only files untouched.

## 13:45 UTC - Map pass 4 round 3: first-frame pickaxe hand-back

- **Map pass 4 round 3 (13:45 UTC):** `ToolOwn` now hands the pickaxe back on the first frame the respawn character has a Humanoid and Backpack, with no 0.6 s + 0.2 s gap, and stops a stale respawn from equipping the new body. Source and tests only; needs a Studio Play frame with a death and an immediate tap. No Boofy read-only or R6 movement file touched.

## 13:50 UTC - Map pass 4 round 5: FieldBag closes the talk box

- **Map pass 4 round 5 (13:50 UTC):** `TalkBox` now closes when FieldBag opens (`_G.HG_bagOpen` or the enabled FieldBag ScreenGui), clears the talk prompt attributes and displayed lines, and restores WalkSpeed; the existing bag, gems and shop panel checks stay. Source and tests only; needs a Studio Play frame showing the box closes and the player can walk. No Boofy read-only or R6 movement file touched.

## 13:55 UTC - Map pass 4 round 9: shutdown retry for refused saves

- **Map pass 4 round 9 (13:55 UTC):** `Save.flush` now retries and awaits every refused snapshot before shutdown returns, clears it on success or a newer stored profile, and keeps it in `pending` when the store still refuses; `retryPending` adds a fresh revision and userId, shared with the 5 s worker. Source and tests only; needs a Studio Play proof once a BindToClose caller is wired. No Boofy read-only or R6 movement file touched.

## 14:00 UTC - Pass 4 loose end: Save.flush bound to BindToClose

- **Pass 4 loose end (14:00 UTC):** `Save.bindShutdown()` now registers one `game:BindToClose` callback that calls `Save.flush()`, guarded by a local `shutdownBound` flag; `VillageCavern.start()` calls it once before the build and before DeepWell starts. Source and tests only; needs a Studio Play proof of a refused write surviving close, and `Save.leave` still needs its `PlayerRemoving` caller. No Boofy read-only or R6 movement file touched.

## 14:05 UTC - Map pass 4 round 6: Deep Well paid pull lock and cooldown

- **Map pass 4 round 6 (14:05 UTC):** `DeepWell` now has a per-player `busy` lock and a 0.5 s `PULL_COOLDOWN` shared by `DeepWell.pull` and `DeepWell.pullMany` through `paidPull`; a second call in the same frame or while the first is saving returns `{ ok = false, reason = "busy" }` or `"cooldown"`, the lock releases on every return and error path, and PlayerRemoving clears both tables. Source and tests only; needs a Studio Play proof of a fast double tap and a bulk pull overlap. No Boofy read-only or R6 movement file touched.

## 14:10 UTC - Map pass 4 round 7: duplicate refund reaches the Wallet

- **Map pass 4 round 7 (14:10 UTC):** `DeepWell.rollOnce` now sends each duplicate refund through `WalletModule().add(player, "shards", DeepWell.DUPLICATE_REFUND, "deepwell duplicate")` once instead of adding to `p.dust` before `push` overwrote it; the Wallet balance, `DW_Shards` and returned `dust` all include the refund, and a failed Wallet call warns. Source and tests only; needs a Studio Play proof of a duplicate pull showing the refund in the Wallet balance. No Boofy read-only or R6 movement file touched.

## 14:15 UTC - Map pass 4 round 8: failed Deep Well load never overwrites saved data

- **Map pass 4 round 8 (14:15 UTC):** `DeepWell` now marks a player `unsafe` when `GetAsync` fails or returns a non-table value; `saveProfile` returns early for unsafe players so the 60 s loop and `PlayerRemoving` never write blank collection or pity over the stored record, and a successful load clears the mark. Source and tests only; needs a Studio Play proof of a failed load followed by a save keeping the old values. No Boofy read-only or R6 movement file touched.

## 14:20 UTC - Map pass 4 round 10: carried heavy core banks on death or respawn

- **Map pass 4 round 10 (14:20 UTC):** `SeamRush` now banks the carried heavy core once through `bankHeld` on `Humanoid.Died`, on a character change in the carry loop, or at the shop; the carrier entry clears before the reward, the old part is destroyed, the old body's speed is restored only when it is still the same body, and the new body is not slowed. Source and tests only; needs a Studio Play frame carrying a core through death and showing the banked reward after respawn. No Boofy read-only or R6 movement file touched.

## 14:25 UTC - Map pass 4 round 11: girl gear saves and loads with the profile

- **Map pass 4 round 11 (14:25 UTC):** `GirlGear` now saves plain `profile.gear` inventory and outfits on drops, `equip`, `equipBest`, `clear` and `PlayerRemoving`, and loads them on `PlayerAdded` and for existing players, rebuilding grade colour from the grade and dressing the look again. Source and tests only; needs a Studio Play frame showing gear and an outfit surviving a real rejoin. No Boofy read-only or R6 movement file touched.

## 14:30 UTC - Map pass 4 round 12: guidance daily progress and paid flags save and load

- **Map pass 4 round 12 (14:30 UTC):** `Guidance` now calls `stash(player, s, true)` when daily counts change in `seamBroke`, `creatureDown` or `sweepCheck`, when `payDaily` marks a slot paid, and when `publishDaily` resets a slot to a new window; `publish` itself still does not save. Source and tests only; needs a Studio Play frame showing daily progress and a paid field task surviving a real rejoin in the same day. No Boofy read-only or R6 movement file touched.

## 14:35 UTC - Map pass 4 round 13: collection page and reveal close on respawn

- **Map pass 4 round 13 (14:35 UTC):** `GirlCardsClient` now hides the collection page and calls `endReveal()` at the top of its `CharacterAdded` handler before the 0.6 s wait, so a respawn closes both the page and the reveal, clears the reveal card and disconnects the reveal heartbeat and skip input; `ResetOnSpawn = false` stays. Source and tests only; needs a Studio Play frame showing the collection page and the reveal both closing on a real respawn. No Boofy read-only or R6 movement file touched.

## 14:40 UTC - Map pass 4 round 14: delayed CharacterAdded ignores a stale rig

- **Map pass 4 round 14 (14:40 UTC):** `PickaxeJuiceClient` now checks `player.Character == character` in `watchCharacter` and after the 0.6 s wait in `CharacterAdded` before binding, so a fast double respawn leaves the old dead rig alone and keeps the current rig bound. Source and tests only; needs a Studio Play fast-respawn frame or log showing hit juice only on the current rig. No Boofy read-only or R6 movement file touched.

## 14:45 UTC - Map pass 4 round 15: reveal and bulk summary close each other before opening

- **Map pass 4 round 15 (14:45 UTC):** `DeepWellClient` now hides the bulk summary and old reveal when a pull starts, hides the summary before a single reveal opens, and calls `hideReveal()` before a bulk summary opens; the old reveal timer is cancelled by the token bump. Source and tests only; needs a Studio Play frame of PULL x1 followed quickly by PULL x10 showing only the summary. No Boofy read-only or R6 movement file touched.

## 14:50 UTC - Map pass 4 round 16: GearPanel and Deep Well close each other

- **Map pass 4 round 16 (14:50 UTC):** `GearPanel` now listens to `DeepWellOpen` to hide itself and sends `GearOpen` from the K path; `DeepWellClient` hides its screen when GEAR is pressed, closes its screen, summary and reveal when `GearOpen` fires, and sends `DeepWellOpen` before showing its screen. Source and tests only; needs a Studio Play frame showing only GearPanel after pressing GEAR inside Deep Well and both opening orders. No Boofy read-only or R6 movement file touched.

## 14:55 UTC - Map pass 4 round 17: second Ready event keeps its toast

- **Map pass 4 round 17 (14:55 UTC):** `DeepWellClient` now gives each Ready event a token and checks it before the delayed fade, on each fade step and before hiding, so an older delayed loop cannot fade or hide a newer toast. Source and tests only; needs a Studio Play frame or harness with two Ready events showing the second toast stays for its full window. No Boofy read-only or R6 movement file touched.

## 15:00 UTC - Map pass 4 round 18: rare-drop banner queue

- **Map pass 4 round 18 (15:00 UTC):** `PickaxeJuiceClient` now queues a second rare-drop banner with `bannerQueue` and `bannerBusy`; the queued banner starts only after the first banner hides. Source and tests only; needs a Studio Play frame of two rare drops in quick succession. No Boofy read-only or R6 movement file touched.

## 15:05 UTC - Map pass 4 round 19: RushHud fits 320 px without or after a camera

- **Map pass 4 round 19 (15:05 UTC):** `RushHud` now falls back to 320 px when the camera is nil and rebinds on `CurrentCamera` changes, so both lines stay inside a 320 px screen with no camera or a replaced camera. Source and tests only; needs a Studio Play frame of the Rush line and Carry line at 320 px. No Boofy read-only or R6 movement file touched.

## 15:10 UTC - Map pass 4 round 20: GearPanel status clears the bottom buttons at 320 px

- **Map pass 4 round 20 (15:10 UTC):** `GearPanel` now gives the wrapped status a 54 px tall, top-aligned, truncated box and moves the bottom buttons down to y 392 in a 456 px panel so the status never covers them at 320 px. Source and tests only; needs a Studio Play frame of GearPanel at 320 px showing the status clear of the bottom buttons. No Boofy read-only or R6 movement file touched.

## 15:15 UTC - Map pass 4 close-out

- **Map pass 4 close-out (15:15 UTC):** 20 rounds planned; 17 fixed with tests only (3 and 5 to 20); 3 skipped (1 and 2 in Boofy read-only files, 4 kept on the skip list and still open); 0 done; 0 real Play frames. `docs/MAP-AUDIT-PASS4.md` now lists every round with fault, fix, commit and proof, the five worst pass 5 faults, and the Play frames the PC chat still owes for rounds 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 and 18 (19 and 20 also need frames). All 20 pass 4 rows are in `docs/PROOF-LEDGER.md` as `TEST ONLY`. No game code changed; no read-only Boofy file or R6 movement file touched.

## 15:20 UTC - Map pass 5 plan and round 2: bag cap and sell-all

- **Map pass 5 plan (15:20 UTC):** Wrote `docs/MAP-AUDIT-PASS5.md` with 20 rounds. Rounds 1 to 5 are the pass 4 close-out five worst faults; rounds 6 to 20 cover seam reads and regrow, creatures, W02/W03 doors, full-bag sell, shop currencies, guide later steps and 320 px phone dead-ends. Round 1 sits in Boofy's read-only `GuidanceHud` and `FieldBag`, so this side skips it.
- **Map pass 5 round 2 (15:20 UTC):** `MiningService` now has a 24-core `CAPACITY` and `isFull`; `addCores` refuses the 25th core with `nil, "full"`; the `PhysicalMining` TAKE prompt and `MiningService.reward` keep the core and show a full-bag toast when refused; `CuttingHouse.sellAll` (alias `sell`) cuts every core through the same Wallet path. Source and tests only; needs a Studio Play frame of a full bag and its sell result at 320 px. No Boofy read-only or R6 movement file touched.

## 15:25 UTC - Map pass 5 round 3: GearPanel and GirlCards fast-tap locks

- **Map pass 5 round 3 (15:25 UTC):** `GearPanel` takes one action at a time through `actionBusy`/`actionRevision`, `beginAction` and `finishAction` for FIT, EQUIP BEST and TAKE ALL OFF, captures the girl id and ignores a late reply; `refresh` skips while busy. `GirlCardsClient` routes edge, page and R swaps through `applyParty` with `partyBusy`/`partyRevision`; `ChangedEv` and `RevealEv` bump the revision so a stale reply cannot overwrite newer pushed state. `test_map_pass5_round3` 3 pass; pass 4 round 13 and round 16 and `test_round3_audit` still pass. Source and tests only; needs a Studio Play rapid double-tap frame. No Boofy read-only or R6 movement file touched.

## 21:45 UTC - Map pass 5 round 4: Save.leave bound to PlayerRemoving

- **Map pass 5 round 4 (21:45 UTC):** Save.bindLeave() connects PlayerRemoving once behind leaveBound and calls Save.leave(player); Save.bindShutdown() calls it, and VillageCavern.start() already calls Save.bindShutdown(). Only server/Save.luau changed; Boot was not touched. Proof: `test_map_pass5_round4` 3 pass; no Studio Play frame yet.

## 21:46 UTC - Map pass 5 round 5: Landing rules confirmed wired

- **Map pass 5 round 5 (21:46 UTC):** No duplicate fix and no source edit. Verified friend wiring with test_map_pass5_round5.py and the existing test_landing_wire.py; Landing.start and Landing.client are called once per player and guarded. Proof: `test_map_pass5_round5` 3 pass; no Studio Play frame yet.

## 21:47 UTC - Map pass 5 round 6: seam regrow covers seams outside BETA_Nodes

- **Map pass 5 round 6 (21:47 UTC):** MiningService.regrow now collects seams from Shared.Seams.all() (with the old BETA_Nodes direct-child loop kept as a fallback), and clears MineStr, Stage, StageName, PaidDust, LastHitPoints, Cracks and Spent on regrow. Only server/MiningService.luau changed. Proof: `test_map_pass5_round6` 3 pass; no Studio Play frame yet.

## 21:48 UTC - Map pass 5 round 7: mixed-player seam hits use one shared count

- **Map pass 5 round 7 (21:48 UTC):** Removed per-player s.hits counting. Prompt and quiet hits both advance and read the shared MineStr attribute on the seam, break when it reaches Hits, set respawnAt and Spent, and quiet hits skip the second hit-interval drop because PhysicalMining already checked its swing interval. Same server/MiningService.luau change set as round 6. Proof: `test_map_pass5_round7` 3 pass; no Studio Play frame yet.

## 21:49 UTC - Map pass 5 round 8: Seams.all box excludes Cracks

- **Map pass 5 round 8 (21:49 UTC):** Seams.luau adds seamBox measured only from the seam's BaseParts, excluding any part under Cracks, and Seams.all uses it; same rule as PhysicalMining.seamBox. Only shared/Seams.luau changed. Proof: `test_map_pass5_round8` 3 pass; no Studio Play frame yet.

## 21:50 UTC - Map pass 5 round 9: prompt-driven seam hits publish shared attributes

- **Map pass 5 round 9 (21:50 UTC):** Prompt hits now publish MineStr, Stage, STAGES[StageName] and PaidDust on the seam, using the same four stage names as PhysicalMining; quiet hits leave PaidDust for PhysicalMining's payout path. Same server/MiningService.luau change set as rounds 6 and 7. Proof: `test_map_pass5_round9` 3 pass; no Studio Play frame yet.

## 21:51 UTC - Map pass 5 round 10: CreatureIdle recognises prefixed and Kind creatures

- **Map pass 5 round 10 (21:51 UTC):** CreatureIdle adds Kind attribute and longest name-suffix alias matching for bat, moth, beetle/grub, crab and skitter, keeps the exact BETA names, and uses the resolved kind for counts and DescendantAdded hook. Only client/CreatureIdle.luau changed. Proof: `test_map_pass5_round10` 3 pass; no Studio Play frame yet.

## 21:52 UTC - Map pass 5 round 11: CreatureShells builds necks for prefixed and Kind creatures

- **Map pass 5 round 11 (21:52 UTC):** CreatureShells adds the same Kind attribute and name-suffix alias resolver and selects every matching model not owned by a player; the existing owner guard stays in place. Only server/CreatureShells.luau changed. Proof: `test_map_pass5_round11` 3 pass; no Studio Play frame yet.

## 21:53 UTC - Map pass 5 round 12: CreatureLife keeps closed-cap base and shut state

- **Map pass 5 round 12 (21:53 UTC):** collectCaps now reuses existing entries keyed by the Cap part, preserves base and shut, skips duplicates with a seen set and only creates entries for new caps. Only server/CreatureLife.luau changed. Proof: `test_map_pass5_round12` 3 pass; no Studio Play frame yet.

## 21:54 UTC - Map pass 5 round 13: TravelDoors clears rifts on each start

- **Map pass 5 round 13 (21:54 UTC):** Doors.start clears the rifts table before the door loop and publishes RiftCount on the holder; the portal loop still runs once. Only server/TravelDoors.luau changed for this round. Proof: `test_map_pass5_round13` 3 pass; no Studio Play frame yet.

## 21:55 UTC - Map pass 5 round 14: TravelDoors refuses travel when Save is missing

- **Map pass 5 round 14 (21:55 UTC):** travel now refuses with Cfg.noSaveMessage and a refused state when Save is nil, and finish accepts that message; a present Save still runs before the teleport attempt. Same server/TravelDoors.luau change set as round 13. Proof: `test_map_pass5_round14` 3 pass; no Studio Play frame yet.

## 21:56 UTC - Map pass 5 round 15: CuttingHouse keeps cores safe on refused cuts

- **Map pass 5 round 15 (21:56 UTC):** cut now peeks at the top core, checks rateFor and numeric sanity before takeCores, and on a refused Wallet add restores the core straight into Mining.cores(player), saves, pushes and keeps the core-safe toast. Only server/CuttingHouse.luau changed. Proof: `test_map_pass5_round15` 3 pass; no Studio Play frame yet.

## 21:57 UTC - Map pass 5 round 16: WalletLogic.spend rejects bad costs before flooring

- **Map pass 5 round 16 (21:57 UTC):** spend now rejects non-number, NaN, infinite and non-positive amounts before flooring, leaving balances unchanged; valid spends still floor and refuse overdraw. Only shared/WalletLogic.luau changed. Proof: `test_map_pass5_round16` 3 pass; no Studio Play frame yet.

## 21:58 UTC - Map pass 5 round 17: Guidance legacyKind reads string-keyed cores

- **Map pass 5 round 17 (21:58 UTC):** legacyKind now counts string-keyed profile.cores entries with pairs while keeping the numeric array branch for the existing pass 3 check, so an old save with one core resumes at CUT THE CORE. Only server/Guidance.luau changed. Proof: `test_map_pass5_round17` 3 pass; no Studio Play frame yet.

## 21:59 UTC - Map pass 5 round 18: Guidance dark step advances only after acceptance

- **Map pass 5 round 18 (21:59 UTC):** tick now sets s.dark = 1 only when the current step key is dark_tier, s.accepted is true and s.dark is below 1, so an early visit does not auto-complete after acceptance. Same server/Guidance.luau change set as round 17. Proof: `test_map_pass5_round18` 3 pass; no Studio Play frame yet.

## 22:00 UTC - Map pass 5 round 19: DeepWellClient fits 320 px and follows camera

- **Map pass 5 round 19 (22:00 UTC):** viewportW now falls back to 320 px and a bindCamera helper follows CurrentCamera, disconnects the old ViewportSize connection and lays out on each change. Only client/DeepWellClient.luau changed. Proof: `test_map_pass5_round19` 3 pass; no Studio Play frame yet.

## 22:01 UTC - Map pass 5 round 20: TalkBox fits 320 px and re-places on resize

- **Map pass 5 round 20 (22:01 UTC):** viewport now falls back to Vector2.new(320, 568) and a camera rebind calls place() on CurrentCamera and ViewportSize changes. Only client/TalkBox.luau changed. Proof: `test_map_pass5_round20` 3 pass; no Studio Play frame yet.

## 22:03 UTC - Map pass 5 close-out

- **Map pass 5 close-out (22:03 UTC):** 20 attempted; round 1 skipped in Boofy read-only `GuidanceHud`/`FieldBag`; rounds 2 to 20 fixed with tests only; 0 done; 0 real Play frames. All 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; friend Pickaxe commits were merged and kept.

## 22:04 UTC - Map pass 6 plan and round 1: TravelDoors watchers bound once

- **Map pass 6 plan and round 1 (22:04 UTC):** `docs/MAP-AUDIT-PASS6.md` lists 20 one-fault rounds from pass 5 new problems and a beta-source scan. Round 1 adds `watchersBound`/`arrivalBound` in `server/TravelDoors.luau` so repeated `Doors.start` keeps one TeleportInitFailed, PlayerRemoving and PlayerAdded arrival watcher. `test_map_pass6_round1` 3 pass; no Studio Play frame. No Boofy read-only or R6 protected file touched.
