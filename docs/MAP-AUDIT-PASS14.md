# MAP-AUDIT-20 pass 14 plan (2026-12-17)

Pass 14 is the next free map pass after `docs/MAP-AUDIT-PASS13.md`; no `PASS14` file existed on current `main` at start. It has 20 fresh rounds; none repeats a pass 6 to pass 13 round. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

Pass 14 also cleans the 10 stale map specs left in the full suite by the pass 13 SeamRush tier guard: the shared `SETUP` in `scripts/test/test_map_pass4_round10.py` now calls `SeamRush.start` with timber, dark and vault `TIERS`; all 15 tests across `test_map_pass4_round10`, `test_map_pass6_round19`, `test_map_pass6_round20`, `test_map_pass7_round19` and `test_map_pass7_round2` pass. The movement pass 13 count-mirror expectation in `scripts/test/test_movement_pass13.py` was updated from the current README count to the recorded `2809` in `docs/MOVEMENT-AUDIT-PASS13.md`; no movement source was touched.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/SeamWalk.luau`: SeamWalk.next accepts a NaN or infinite wanted step as a valid step and returns NaN coordinates. | Added a length finite check after the step length: returns px, pz, "hold" with the start clearance instead of trying the bad step. | `test_map_pass14_round1` 3 tests: source pins the finite guard before try and the hold return; simulation gives hold for NaN/inf steps and keeps a normal step. Studio Play frame owed. |
| 2 | `server/SeamWalk.luau`: SeamWalk.clearance returns math.huge for a NaN or infinite position, so the caller believes it is clear of every seam. | Added a finite position guard at the top of clearance that returns 0 before the seam loop. | `test_map_pass14_round2` 3 tests: source pins the finite guard before math.huge and the 0 return; simulation maps NaN/inf to 0 and keeps a clear normal distance. Studio Play frame owed. |
| 3 | `server/SeamWalk.luau`: SeamWalk.pullOut starts from a NaN or infinite position and returns NaN coordinates instead of the body home. | Added a finite start guard to pullOut that returns hx, hz with the home clearance before the ring search. | `test_map_pass14_round3` 3 tests: source pins the guard before the 12-ring loop and the home return; simulation returns home for NaN/inf and keeps a normal start. Studio Play frame owed. |
| 4 | `client/GaleWind.luau`: GaleWind.stop clears the gale flags but never clears HG_GaleAirJump, so the extra air jump stays after the wind ends. | Added player:SetAttribute("HG_GaleAirJump", 0) in stop after HG_GaleWindActive is cleared. | `test_map_pass14_round4` 3 tests: source pins the air-jump clear after active false; simulation stop resets all gale attributes. Studio Play frame owed. |
| 5 | `client/VerdantRoots.luau`: VerdantRoots.play accepts a NaN or infinite Vector3 root and builds NaN effects from it. | Extended the Vector3 guard with component NaN checks and math.abs finite checks before inserting a root target. | `test_map_pass14_round5` 3 tests: source pins the component and magnitude finite checks before table.insert; simulation filters NaN/inf roots and keeps a valid root. Studio Play frame owed. |
| 6 | `client/BetaClientLink.luau`: BetaClientLink.waitForFolder with a NaN or infinite timeout never ends because the deadline is not finite. | Normalized a NaN, +/-infinity or non-positive timeout to 0 before the deadline is computed. | `test_map_pass14_round6` 3 tests: source pins the timeout guard before the deadline; simulation clamps NaN/inf to 0 and keeps 15. Studio Play frame owed. |
| 7 | `server/UltimateBoot.luau`: UltimateBoot calls GirlUltimate.start() without pcall, so a start throw kills the boot script with no warning. | Wrapped GirlUltimate.start in pcall; a failed start warns with the error and returns before the started print. | `test_map_pass14_round7` 3 tests: source pins the pcall and the warn return; simulation warns on throw and prints on a normal start. Studio Play frame owed. |
| 8 | `server/MineAir.luau`: MineAir.dust passes a NaN or infinite amount into math.floor and ParticleEmitter:Emit. | Coerced amount with tonumber and replaced nil, NaN or +/-infinity with 10 before the Emit count. | `test_map_pass14_round8` 3 tests: source pins tonumber, the finite guard and the sanitized Emit; simulation maps NaN/inf to 10, keeps 3 and clamps 0 to 1. Studio Play frame owed. |
| 9 | `server/DayCycle.luau`: DayCycle.start reads a NaN or infinite HG_HoldHour attribute into hourNow without a finite check. | Added a finite startHour guard that replaces NaN or +/-infinity with 8.0 before modulo 24. | `test_map_pass14_round9` 3 tests: source pins the guard before hourNow modulo; simulation maps NaN/inf to 8.0 and keeps 19. Studio Play frame owed. |
| 10 | `server/DayCycle.luau`: DayCycle.start sets running=true before the first apply and Heartbeat connection, so a throw leaves the cycle unstartable. | Moved running = true to after DayCycle.apply and after the Heartbeat connection is made. | `test_map_pass14_round10` 3 tests: source pins apply and Heartbeat connect before running true; simulation leaves the cycle retryable after a failed apply. Studio Play frame owed. |
| 11 | `server/GirlCards.luau`: GirlCards.start returns early when remotes already exist without binding revealEvent and changedEvent, so pushes and reveals stay silent. | Bound revealEvent and changedEvent from the existing folder before the early return. | `test_map_pass14_round11` 3 tests: source pins both bindings before the already-started print; simulation binds the existing events on the early return. Studio Play frame owed. |
| 12 | `server/GirlCards.luau`: GirlCards.start completeness check omits the SetMode remote, so a partial folder without SetMode is kept and card mode changes fail. | Added folder:FindFirstChild("SetMode") to the completeness condition between SetParty and Reveal. | `test_map_pass14_round12` 3 tests: source pins SetMode between SetParty and Reveal in the condition; simulation treats a folder without SetMode as incomplete. Studio Play frame owed. |
| 13 | `server/GirlUltimate.luau`: GirlUltimate.fire never clears HG_UltReason after a successful fire, leaving an old refusal reason on the player. | Added player:SetAttribute("HG_UltReason", nil) after the apply call and before s.charge is reset. | `test_map_pass14_round13` 3 tests: source pins the clear after apply and before the charge reset; simulation keeps a refusal reason and clears it on success. Studio Play frame owed. |
| 14 | `server/FallSave.luau`: FallSave FallControl Count and Forget with no player online index a nil player key instead of returning safely. | Added a missing-who guard in FallControl.OnInvoke: Count returns 0 and other actions return nil. | `test_map_pass14_round14` 3 tests: source pins the guard before the Count branch and both safe returns; simulation returns 0 for Count and nil for Forget with no players. Studio Play frame owed. |
| 15 | `server/Hoverboard.luau`: Hoverboard.equip connects only Humanoid.Died, so a character removed without dying leaves the board and riding entry alive. | Connected player.CharacterRemoving in equip to drop the same character board, stored removeConn, and disconnected it in dropBoard. | `test_map_pass14_round15` 3 tests: source pins removeConn creation and the disconnect before the weld cleanup; simulation drops only the matching character. Studio Play frame owed. |
| 16 | `server/NpcTalk.luau`: NpcTalk.start sets started=true before creating the remote and wiring, so a wiring throw leaves start permanently skipped. | Moved started = true to after the remote creation and the DescendantAdded connection, next to the final dressed publish. | `test_map_pass14_round16` 3 tests: source pins remote creation and DescendantAdded before started true; simulation leaves start retryable after a failed wiring call. Studio Play frame owed. |
| 17 | `server/ToyPalette.luau`: ToyPalette.rimInteractables lacks the HollowRings skip, so it recolors shop parts on the Hollow Lanterns map while apply skips it. | Added the HollowRings guard at the top of rimInteractables that prints the skip and returns 0. | `test_map_pass14_round17` 3 tests: source pins the HollowRings guard before the rims list and the 0 return; simulation skips rims when HollowRings exists and keeps the normal path. Studio Play frame owed. |
| 18 | `client/WorldMotionClient.luau`: WorldMotionClient.tickCast keeps destroyed cast and creature rows forever instead of pruning them. | Reworked both tickCast loops to walk backwards, remove dead cast and creature rows, and update only live rows. | `test_map_pass14_round18` 3 tests: source pins both reverse loops and both table.remove calls; simulation removes the dead cast row and keeps the live one. Studio Play frame owed. |
| 19 | `client/PhotoHelper.luau`: PhotoHelper.shoot always casts the sight ray with toTarget.Unit and dist minus 0.5, so a target at the camera gives a zero unit vector and a negative ray. | Guarded the ray behind dist > 0.5 and set the sight label to "too close to sight" when dist <= 0.5. | `test_map_pass14_round19` 3 tests: source pins the dist-guarded ray and the too-close label; simulation returns too close at dist 0 and blocked/clear at dist 5. Studio Play frame owed. |
| 20 | `server/SeamRush.luau`: SeamRush.freeSpot returns FIRST_SPOT without checking it is a finite Vector3, so a bad hook value goes into buildVein. | Validated FIRST_SPOT as a Vector3 with finite components before returning it; a bad value is consumed and freeSpot returns nil. | `test_map_pass14_round20` 3 tests: source pins the Vector3 and finite component checks before the return; simulation accepts a real finite spot and rejects a string or NaN spot. Studio Play frame owed. |

## Pass 14 rules

- Status: no round is done; every fixed round stays `TEST ONLY` until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item; each round is fresh against passes 6 to 13.
- No round is skipped; no Boofy read-only file, protected R6 file, movement or pickaxe source is edited.
- Pass 8 commit `180ace49` (read-only `GuidanceHud`, `BagClient`, `HudClient`) is not reverted; the breach stays recorded on both boards. The pass 9/10/11 carry round 1 `WalletHud`/`GuidanceHud` 320 px overlap stays skipped and logged for Boofy.
- Each round writes 3 tests first and shows them failing on the old source before the fix; the tests are `scripts/test/test_map_pass14_roundN.py`.
- No `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish work is edited.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: `SeamWalk.luau` - SeamWalk.next accepts a NaN or infinite wanted step as a valid step and returns NaN coordinates. | `test_map_pass14_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `SeamWalk.luau` - SeamWalk.clearance returns math.huge for a NaN or infinite position, so the caller believes it is clear of every seam. | `test_map_pass14_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: `SeamWalk.luau` - SeamWalk.pullOut starts from a NaN or infinite position and returns NaN coordinates instead of the body home. | `test_map_pass14_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: `GaleWind.luau` - GaleWind.stop clears the gale flags but never clears HG_GaleAirJump, so the extra air jump stays after the wind ends. | `test_map_pass14_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: `VerdantRoots.luau` - VerdantRoots.play accepts a NaN or infinite Vector3 root and builds NaN effects from it. | `test_map_pass14_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: `BetaClientLink.luau` - BetaClientLink.waitForFolder with a NaN or infinite timeout never ends because the deadline is not finite. | `test_map_pass14_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: `UltimateBoot.luau` - UltimateBoot calls GirlUltimate.start() without pcall, so a start throw kills the boot script with no warning. | `test_map_pass14_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `MineAir.luau` - MineAir.dust passes a NaN or infinite amount into math.floor and ParticleEmitter:Emit. | `test_map_pass14_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `DayCycle.luau` - DayCycle.start reads a NaN or infinite HG_HoldHour attribute into hourNow without a finite check. | `test_map_pass14_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `DayCycle.luau` - DayCycle.start sets running=true before the first apply and Heartbeat connection, so a throw leaves the cycle unstartable. | `test_map_pass14_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `GirlCards.luau` - GirlCards.start returns early when remotes already exist without binding revealEvent and changedEvent, so pushes and reveals stay silent. | `test_map_pass14_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `GirlCards.luau` - GirlCards.start completeness check omits the SetMode remote, so a partial folder without SetMode is kept and card mode changes fail. | `test_map_pass14_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `GirlUltimate.luau` - GirlUltimate.fire never clears HG_UltReason after a successful fire, leaving an old refusal reason on the player. | `test_map_pass14_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `FallSave.luau` - FallSave FallControl Count and Forget with no player online index a nil player key instead of returning safely. | `test_map_pass14_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `Hoverboard.luau` - Hoverboard.equip connects only Humanoid.Died, so a character removed without dying leaves the board and riding entry alive. | `test_map_pass14_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `NpcTalk.luau` - NpcTalk.start sets started=true before creating the remote and wiring, so a wiring throw leaves start permanently skipped. | `test_map_pass14_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: `ToyPalette.luau` - ToyPalette.rimInteractables lacks the HollowRings skip, so it recolors shop parts on the Hollow Lanterns map while apply skips it. | `test_map_pass14_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `WorldMotionClient.luau` - WorldMotionClient.tickCast keeps destroyed cast and creature rows forever instead of pruning them. | `test_map_pass14_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `PhotoHelper.luau` - PhotoHelper.shoot always casts the sight ray with toTarget.Unit and dist minus 0.5, so a target at the camera gives a zero unit vector and a negative ray. | `test_map_pass14_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `SeamRush.luau` - SeamRush.freeSpot returns FIRST_SPOT without checking it is a finite Vector3, so a bad hook value goes into buildVein. | `test_map_pass14_round20` 3 pass; no Studio Play frame. |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/SeamWalk.luau`
- **Roasted:** SeamWalk.next accepts a NaN or infinite wanted step as a valid step and returns NaN coordinates.
- **Fixed:** Added a length finite check after the step length: returns px, pz, "hold" with the start clearance instead of trying the bad step.
- **Verified:** `test_map_pass14_round1` 3 pass: source pins the finite guard before try and the hold return; simulation gives hold for NaN/inf steps and keeps a normal step. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/SeamWalk.luau`
- **Roasted:** SeamWalk.clearance returns math.huge for a NaN or infinite position, so the caller believes it is clear of every seam.
- **Fixed:** Added a finite position guard at the top of clearance that returns 0 before the seam loop.
- **Verified:** `test_map_pass14_round2` 3 pass: source pins the finite guard before math.huge and the 0 return; simulation maps NaN/inf to 0 and keeps a clear normal distance. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/SeamWalk.luau`
- **Roasted:** SeamWalk.pullOut starts from a NaN or infinite position and returns NaN coordinates instead of the body home.
- **Fixed:** Added a finite start guard to pullOut that returns hx, hz with the home clearance before the ring search.
- **Verified:** `test_map_pass14_round3` 3 pass: source pins the guard before the 12-ring loop and the home return; simulation returns home for NaN/inf and keeps a normal start. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/client/GaleWind.luau`
- **Roasted:** GaleWind.stop clears the gale flags but never clears HG_GaleAirJump, so the extra air jump stays after the wind ends.
- **Fixed:** Added player:SetAttribute("HG_GaleAirJump", 0) in stop after HG_GaleWindActive is cleared.
- **Verified:** `test_map_pass14_round4` 3 pass: source pins the air-jump clear after active false; simulation stop resets all gale attributes. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/client/VerdantRoots.luau`
- **Roasted:** VerdantRoots.play accepts a NaN or infinite Vector3 root and builds NaN effects from it.
- **Fixed:** Extended the Vector3 guard with component NaN checks and math.abs finite checks before inserting a root target.
- **Verified:** `test_map_pass14_round5` 3 pass: source pins the component and magnitude finite checks before table.insert; simulation filters NaN/inf roots and keeps a valid root. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/client/BetaClientLink.luau`
- **Roasted:** BetaClientLink.waitForFolder with a NaN or infinite timeout never ends because the deadline is not finite.
- **Fixed:** Normalized a NaN, +/-infinity or non-positive timeout to 0 before the deadline is computed.
- **Verified:** `test_map_pass14_round6` 3 pass: source pins the timeout guard before the deadline; simulation clamps NaN/inf to 0 and keeps 15. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/UltimateBoot.luau`
- **Roasted:** UltimateBoot calls GirlUltimate.start() without pcall, so a start throw kills the boot script with no warning.
- **Fixed:** Wrapped GirlUltimate.start in pcall; a failed start warns with the error and returns before the started print.
- **Verified:** `test_map_pass14_round7` 3 pass: source pins the pcall and the warn return; simulation warns on throw and prints on a normal start. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/MineAir.luau`
- **Roasted:** MineAir.dust passes a NaN or infinite amount into math.floor and ParticleEmitter:Emit.
- **Fixed:** Coerced amount with tonumber and replaced nil, NaN or +/-infinity with 10 before the Emit count.
- **Verified:** `test_map_pass14_round8` 3 pass: source pins tonumber, the finite guard and the sanitized Emit; simulation maps NaN/inf to 10, keeps 3 and clamps 0 to 1. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/server/DayCycle.luau`
- **Roasted:** DayCycle.start reads a NaN or infinite HG_HoldHour attribute into hourNow without a finite check.
- **Fixed:** Added a finite startHour guard that replaces NaN or +/-infinity with 8.0 before modulo 24.
- **Verified:** `test_map_pass14_round9` 3 pass: source pins the guard before hourNow modulo; simulation maps NaN/inf to 8.0 and keeps 19. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/server/DayCycle.luau`
- **Roasted:** DayCycle.start sets running=true before the first apply and Heartbeat connection, so a throw leaves the cycle unstartable.
- **Fixed:** Moved running = true to after DayCycle.apply and after the Heartbeat connection is made.
- **Verified:** `test_map_pass14_round10` 3 pass: source pins apply and Heartbeat connect before running true; simulation leaves the cycle retryable after a failed apply. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau`
- **Roasted:** GirlCards.start returns early when remotes already exist without binding revealEvent and changedEvent, so pushes and reveals stay silent.
- **Fixed:** Bound revealEvent and changedEvent from the existing folder before the early return.
- **Verified:** `test_map_pass14_round11` 3 pass: source pins both bindings before the already-started print; simulation binds the existing events on the early return. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau`
- **Roasted:** GirlCards.start completeness check omits the SetMode remote, so a partial folder without SetMode is kept and card mode changes fail.
- **Fixed:** Added folder:FindFirstChild("SetMode") to the completeness condition between SetParty and Reveal.
- **Verified:** `test_map_pass14_round12` 3 pass: source pins SetMode between SetParty and Reveal in the condition; simulation treats a folder without SetMode as incomplete. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/server/GirlUltimate.luau`
- **Roasted:** GirlUltimate.fire never clears HG_UltReason after a successful fire, leaving an old refusal reason on the player.
- **Fixed:** Added player:SetAttribute("HG_UltReason", nil) after the apply call and before s.charge is reset.
- **Verified:** `test_map_pass14_round13` 3 pass: source pins the clear after apply and before the charge reset; simulation keeps a refusal reason and clears it on success. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/server/FallSave.luau`
- **Roasted:** FallSave FallControl Count and Forget with no player online index a nil player key instead of returning safely.
- **Fixed:** Added a missing-who guard in FallControl.OnInvoke: Count returns 0 and other actions return nil.
- **Verified:** `test_map_pass14_round14` 3 pass: source pins the guard before the Count branch and both safe returns; simulation returns 0 for Count and nil for Forget with no players. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/server/Hoverboard.luau`
- **Roasted:** Hoverboard.equip connects only Humanoid.Died, so a character removed without dying leaves the board and riding entry alive.
- **Fixed:** Connected player.CharacterRemoving in equip to drop the same character board, stored removeConn, and disconnected it in dropBoard.
- **Verified:** `test_map_pass14_round15` 3 pass: source pins removeConn creation and the disconnect before the weld cleanup; simulation drops only the matching character. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/NpcTalk.luau`
- **Roasted:** NpcTalk.start sets started=true before creating the remote and wiring, so a wiring throw leaves start permanently skipped.
- **Fixed:** Moved started = true to after the remote creation and the DescendantAdded connection, next to the final dressed publish.
- **Verified:** `test_map_pass14_round16` 3 pass: source pins remote creation and DescendantAdded before started true; simulation leaves start retryable after a failed wiring call. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/server/ToyPalette.luau`
- **Roasted:** ToyPalette.rimInteractables lacks the HollowRings skip, so it recolors shop parts on the Hollow Lanterns map while apply skips it.
- **Fixed:** Added the HollowRings guard at the top of rimInteractables that prints the skip and returns 0.
- **Verified:** `test_map_pass14_round17` 3 pass: source pins the HollowRings guard before the rims list and the 0 return; simulation skips rims when HollowRings exists and keeps the normal path. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/client/WorldMotionClient.luau`
- **Roasted:** WorldMotionClient.tickCast keeps destroyed cast and creature rows forever instead of pruning them.
- **Fixed:** Reworked both tickCast loops to walk backwards, remove dead cast and creature rows, and update only live rows.
- **Verified:** `test_map_pass14_round18` 3 pass: source pins both reverse loops and both table.remove calls; simulation removes the dead cast row and keeps the live one. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/client/PhotoHelper.luau`
- **Roasted:** PhotoHelper.shoot always casts the sight ray with toTarget.Unit and dist minus 0.5, so a target at the camera gives a zero unit vector and a negative ray.
- **Fixed:** Guarded the ray behind dist > 0.5 and set the sight label to "too close to sight" when dist <= 0.5.
- **Verified:** `test_map_pass14_round19` 3 pass: source pins the dist-guarded ray and the too-close label; simulation returns too close at dist 0 and blocked/clear at dist 5. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/server/SeamRush.luau`
- **Roasted:** SeamRush.freeSpot returns FIRST_SPOT without checking it is a finite Vector3, so a bad hook value goes into buildVein.
- **Fixed:** Validated FIRST_SPOT as a Vector3 with finite components before returning it; a bad value is consumed and freeSpot returns nil.
- **Verified:** `test_map_pass14_round20` 3 pass: source pins the Vector3 and finite component checks before the return; simulation accepts a real finite spot and rejects a string or NaN spot. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

## Stale spec cleanup and movement count mirror

- The 10 stale map specs all failed because the shared headless setup called `SeamRush.start()` without cavern tiers, while pass 13 round 14 now returns until `cavernTiers` exists. `scripts/test/test_map_pass4_round10.py` now passes the three-tier table; focused run of the five modules plus `test_movement_pass13`: 35 tests OK. No source change for this cleanup.
- `test_movement_pass13` compared the current README suite count with the count recorded in `docs/MOVEMENT-AUDIT-PASS13.md` (2809). Map passes changed the README count, so the assertion now checks the recorded `2809` only; movement source and its pass 13 report were not changed. Upstream movement pass 14 later landed the same pin; the rebased tree has no movement-pass-13 diff.
- HL/LM parity: the parallel `66493efe` map tree added the same map source copies under `projects/hidden-gems/Server`, `Client` and `Shared` and requires all unpatched files to match BETA. Pass 14 mirrored the 14 unpatched BETA files it changed into the map tree, and applied the FallSave no-player guard and the two GirlCards start fixes to the map copies while keeping their own map-specific patches. This keeps the HL/LM map places on the same pass 14 fixes.
- Five older source-pin specs were updated to match the fixed source, not weakened: `test_blocky_body` and `test_ultimate` now look for `pcall(GirlUltimate.start)` (and the boot order uses that call); `test_map_pass8_round8` checks the `started` guard block and that `started = true` comes after the remote is created; `test_map_pass10_round15` slices the new backward creature loop; `test_seam_walk` uses the final `"hold"` return so it still checks escape before hold while the new non-finite guard holds at the start.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** all 20 test files ran against the old source as 60 tests; 0 passed (54 failures and 6 errors from missing fixed phrases). After the fixes all 60 pass.
- **After fixes:** all 20 files `scripts/test/test_map_pass14_round1.py` to `round20.py` ran 60 tests, 60 pass, 0 fail, 0 skip. Stale map specs and movement count mirror: 35 tests pass.
- **Checks:** `test_all_luau_parse` 145 BETA src files, 0 syntax errors (0 rejected outside src); beta Rojo build ok; `maintain.py --check --tests 2994`, `day_page.py --check`, `queue_check.py`, `baseline.py verify`, `proof_ledger.py --check` pass. Full suite on the final rebased tree with `.tools/luau`: 2994 tests, 8 skipped, 19 failures + 1 error, 0 pass 14.
- **Outside-pass failures (full suite):** 1 error `test_card_render` (missing DejaVu font); 1 HL/LM parity `MovePoseRunner.luau` mismatch from parallel movement pass 14; 3 `test_map_pass3_round20` stale PickaxeClient banner/respawn pins; 1 `test_movement_pass14` count mirror (its report records 2936, map pass 14 raises the suite to 2994; movement pass 14 owns it); 3 `test_pickaxe_pass337` stale pins/count mirror; 8 `test_proof_contract` old hashes; 1 `test_save_gap` old hash; 1 `test_round17_audit` stale popFlash pin; 1 `test_standing_rules` BOARD-BOOFY silent. None is in pass 14; the 10 stale map specs and the movement pass 13 count mirror now pass.
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement or pickaxe source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched.
- **Needs:** Master's PC Studio Play frames for all 20 rounds (and all earlier TEST ONLY rounds); Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.
