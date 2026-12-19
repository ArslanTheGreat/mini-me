# Pickaxe Feel Pass 96 notes (TEST ONLY)

Closed 2026-12-19 03:10 CST (Saturday). Fix commit `24a293146`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: held pickaxe and its glow across world-state changes: respawn, rejoin, zone teleport (street, plaza, Cutting House, Great Tree route), tier swap while carry is suspended on a ride or while a card/talk prompt is open, and hint toast timing against the seam break. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed.

## Faults fixed in lane
1. **Tier swap while suspended or prompt open.** Carry attach only read ride state, so a tier swap while a card or talk prompt was open started unsuspended for a step, and the new tier key was missing until a normal step. Attach now also reads `promptOpenNow()` at once, writes the new `HG_PickCarryTier` key immediately, and calls `setSuspendedAttrs` when suspended. `CharacterAdded` also reads prompt open after the ride refresh.
2. **Respawn and rejoin.** Carry reset and attach paths clear attributes and stage, set tier key and suspended attrs, and Juice `watchCharacter` now clears `lastArcWall` along with swing timing so the first click after a new life or rejoin has a fresh arc clock.
3. **Zone teleport.** Carry teleport reset already cleared swing and air state; now also clears leftover drop, swing lean, swing lift, pace, run, strafe, back, turn, pivot, accel and last speed before writing `HG_PickSwingReset` once, so the next zone arrival has clean carry and glow. Tier key is not cleared.
4. **Suspended tier swap in Juice.** Existing bindTool swap `clearLook`, tier key update and prompt/ride silence watchers kept; added pass 96 marker, ready print and world-state reset coverage.

## Outside-lane findings (reported, not edited)
- **Prompt break toast order (MiningService):** `MiningService.onPrompt` calls `reward()` (which calls `Save.toast("Found a ...")`) before `setSpent(model, true)` on the same break. The toast can therefore set `BETA_Toast`/`BETA_ToastAt` before the seam Spent attribute and prompt state update. Physical break order is fine: collapse, breakSound, popCore (spawn core, Save.toast, CorePop) then breaking Impact. Reported for owner; MiningService, PhysicalMining and HUD were not edited.
- **HUD hint toast:** `projects/hidden-gems/Client/HUD.luau` pushes `BETA_Toast` on `BETA_ToastAt`; `Save.toast` sets Toast then ToastAt. Out of lane, read only.
- **MineLifeClient** still does not read ride, card open or TalkOpen (pass 95 finding left alone for the owner).
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, `PhysicalMining.luau`, `MiningService.luau`, `Ride.luau`, map, movement, mine files, Boofy's 13 read-only HUD files and `SAVE-LOCK.md` were only read.

## Forge pattern kept
One hit per click, stat-driven hit, pick head position visual only, bare hand does nothing, no Juice `SetAttribute`. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.054s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.040s OK`.
- Focused pickaxe: `Ran 2241 tests in 1.941s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.203s OK (skipped=11)`.
- Count mirror 9869 before merge; 9909 final on merged tree (origin card audit passes 57 and 58 plus 20 pass 96 tests).
