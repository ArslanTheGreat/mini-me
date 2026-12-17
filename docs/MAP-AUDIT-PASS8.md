# MAP-AUDIT-20 pass 8 plan (2026-12-17)

**Status: CLOSED ON PLAN SIDE; FINAL QC PASSED; NO ROUND IS DONE.** Pass 8 rounds 1 to 20 are fixed with tests only. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `Save.retryPending` writes a new revision but leaves the live session's `HG_SaveState` attribute at `retry` until the next save or publish. | `server/Save.luau` | code test retries a pending save and sees `HG_SaveState` back at `ready`; Studio Play rejoin frame. |
| 2 | A spyglass camera swap without the `CurrentCamera` signal only catches up on the next toggle, because `useTool` does not refresh the tool view before it fires the use. | `client/ToolInput.luau` | code test swaps camera with no signal and sees the next tap restore the old camera and zoom the new one; Studio Play frame. |
| 3 | `DeepWell` pull results carry no collection, so the client fallback after a failed `getState` keeps the old collection list. | `server/DeepWell.luau`, `client/DeepWellClient.luau` | code test makes `getState` fail after a bulk pull and sees the result collection drawn; Studio Play bulk frame. |
| 4 | A failed refusal `getState` refresh has no retry timer, so balance and pity stay stale until the next action. | `client/DeepWellClient.luau` | code test fails the refusal refresh, runs the retry timer and sees fresh state applied; Studio Play refused pull frame. |
| 5 | `UltimateCinema.finish` restores only the captured camera, so a camera swap between the last frame and finish is not bound first. | `client/UltimateCinema.luau` | code test and source check see `bindLiveCamera()` at the top of `finish` before restore; Studio Play frame. |
| 6 | Creature kind names are duplicated in `CreatureLife`, `CreatureShells` and `CreatureIdle`. | `shared/CreatureKinds.luau` | code test and headless check see one shared alias table and all three modules requiring it; Studio Play creature frame. |
| 7 | `DeepWell.addDust` captures `Wallet.add`'s boolean ok as the balance, so the no-profile branch returns 0 and a refused profile add is treated as paid. | `server/DeepWell.luau` | code test pays a no-profile player and refuses a profile add without changing dust; Studio Play seam frame. |
| 8 | `NpcTalk.start` has no started guard, so a second start stacks another `Triggered` handler on each existing prompt. | `server/NpcTalk.luau` | code test pins one guarded start and one handler per prompt; Studio Play talk frame. |
| 9 | `NpcTalk`'s `last` click-memory table is keyed by player and never cleared on `PlayerRemoving`. | `server/NpcTalk.luau` | code test pins `PlayerRemoving` cleanup before the scan; Studio session log. |
| 10 | `GuidanceHud` panels are fixed 566 wide and the field guide is fixed 250 high at y 360, overflowing a 320 x 568 phone. | `client/GuidanceHud.luau` | code test pins viewport-clamped width and height plus camera rebind; Studio Play phone frame. |
| 11 | `BagClient` connects `workspace.CurrentCamera`'s viewport signal unguarded at load and never rebinds after a camera swap. | `client/BagClient.luau` | code test pins guarded camera binding, disconnect and `CurrentCamera` hook; Studio Play bag frame. |
| 12 | `HudClient.wirePops` still lists `MAP` after the button became `RIDE`, so RIDE gets no tap pop. | `client/HudClient.luau` | code test pins `RIDE` in the wire list and no `MAP`; Studio Play tap frame. |
| 13 | `CuttingHouse.gradeNameFor` falls back to `I` for a numeric `core.grade`, so a grade 2 to 5 core without `gradeName` pays as grade I. | `server/CuttingHouse.luau` | code test prices numeric grades and bonus clamp through `rateFor`; Studio Play cut frame. |
| 14 | `CuttingHouse.sellAll` returns `false, "no cores"` when the first `cut` failed for a wallet or rate reason. | `server/CuttingHouse.luau` | code test refuses a cut by wallet and sees `wallet refused`, and empty stays `no cores`; Studio Play sell frame. |
| 15 | `Claim.setPendingText` clears the sign and prompt but never resets the `Claim_Pending` HUD chip after a collect. | `server/Claim.luau` | code test collects pending and sees `Claim_Pending` set to 0; Studio Play collect frame. |
| 16 | `Claim.onPlayerAdded` overwrites an existing `plot.pending` with offline time, losing failed-trickle pending already waiting. | `server/Claim.luau` | code test pins add-to-existing with the offline cap clamp; Studio Play rejoin frame. |
| 17 | `ServerGuard.deaths` and `ServerGuard.fixes` are keyed by player and never cleared on `PlayerRemoving`. | `server/ServerGuard.luau` | code test pins both clears inside one `PlayerRemoving` connection; Studio session log. |
| 18 | `GuidanceHud.setBeam` skips its `"name"` sentinel by value (`home ~= "name"`), so the key string is indexed and a beam change errors. | `client/GuidanceHud.luau` | code test pins the key guard (`part ~= "name"`) and real part restore; Studio Play marker frame. |
| 19 | `RushHud`'s carry line at y 350 overlaps the `GuidanceHud` field guide button (y 320 to 352). | `client/RushHud.luau` | code test reads both layout numbers and sees no overlap while staying above the bottom bar; Studio Play carry frame. |
| 20 | `DeepWellClient.tickDust` has no token, so a late old counter tick can overwrite a newer pull's balance. | `client/DeepWellClient.luau` | code test interleaves two pulls and sees the newest balance hold after the old tick stops; Studio Play double pull frame. |

## Pass 8 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.
- No parked chibis, mine, movement, pickaxe, `SAVE-LOCK.md`, `BOARD-BOOFY.md` or Studio work was edited.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: `Save.load` keeps the player on the session; `retryPending` sets the matching live session player's `HG_SaveState` to `ready` after a successful retry. | `test_map_pass8_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `ToolInput` declares a forward `syncHook`, `useTool` calls it before `equippedTool()`, and `syncHook = sync` is set after `sync`. | `test_map_pass8_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: `DeepWell.pull` and `pullMany` include `collection`; `DeepWellClient` single and bulk fallbacks use `result.collection or state.collection`. | `test_map_pass8_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: `retryRefresh()` increments a token, waits 1 s, re-invokes `getState` and applies the result; both refusal paths call it when the first refresh fails. | `test_map_pass8_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: `Cinema.finish` calls `bindLiveCamera()` before restoring the active camera's type and CFrame. | `test_map_pass8_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: new `shared/CreatureKinds.luau` owns `ALIASES` and `slug`; `CreatureLife`, `CreatureShells` and `CreatureIdle` require it; old alias assertions and headless shims updated. | `test_map_pass8_round6` 3 pass; existing creature tests pass; no Studio Play frame. |
| 7 | FIXED test-only: `DeepWell.addDust` captures `callOk, added, balance` in both branches, treats `added == false` as refused, falls back to wallet balance in the no-profile branch and `walletShards` in the profile branch. | `test_map_pass8_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `NpcTalk.start` has a `started` flag, returns the cached `NpcTalk.dressed` count on a second call and stores the count on success. | `test_map_pass8_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `NpcTalk.start` connects `Players.PlayerRemoving` and clears `last[player]`. | `test_map_pass8_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `GuidanceHud` has `layout()` clamped to viewport width `min(566, max(280, viewport.X - 24))` and guide height `min(250, max(150, viewport.Y - 372))`; `bindCamera()` guards and rebinds the viewport signal. | `test_map_pass8_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `BagClient` replaces the raw listener with guarded `bindCamera()`, disconnects the old camera connection, follows `CurrentCamera` and calls `fitWidth()`. | `test_map_pass8_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `HudClient.wirePops` names list is `BAG, GEMS, PARTY, RIDE, SHOP, SET`. | `test_map_pass8_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `CuttingHouse.gradeNameFor` uses `gradeName` when present and otherwise `letters[clamp(floor(tonumber(core.grade) or 1), 1, #letters)]`. | `test_map_pass8_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `CuttingHouse.sellAll` keeps `local reason = "no cores"`, captures `why` from `cut` and returns `false, reason` when nothing sold. | `test_map_pass8_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `Claim.setPendingText` else branch finds the online owner and calls `SetAttribute("Claim_Pending", 0)`. | `test_map_pass8_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `Claim.onPlayerAdded` adds offline time to `(plot.pending or 0)` and clamps to `plot.rate * (Claim.OFFLINE_CAP / 60)`. | `test_map_pass8_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: `Guard.start` connects `Players.PlayerRemoving` and clears `deaths[player]` and `fixes[player]`. | `test_map_pass8_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `GuidanceHud.setBeam` sentinel guard is now `part ~= "name"`. | `test_map_pass8_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `RushHud` carry line moved from y 350 to y 384, below the field guide button and above the bottom bar. | `test_map_pass8_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `tickDust` keeps `dustToken`, increments it per call and bails on token mismatch before each loop step and before the final write. | `test_map_pass8_round20` 3 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1

- **Roasted:** `Save.retryPending` updated the session revision but never touched `HG_SaveState`, so a successful background retry left the save badge at `retry` until the next save or publish.
- **Fixed:** `Save.load` stores the player on the session; the successful retry loop sets the matching live session player's `HG_SaveState` to `ready`.
- **Verified:** `test_map_pass8_round1` 3 pass (source + headless retry); existing `test_map_pass7_round15` and `test_map_pass4_round9` pass.
- **New problems:** A retry that hits a revision conflict still leaves `HG_SaveState` at `retry` and does not mark the session conflict/unwritable; carry to pass 9.

### Round 2

- **Roasted:** A camera swap that lands without the `CurrentCamera` signal is only followed on the next spyglass toggle, because `useTool` fired the use without refreshing the tool view.
- **Fixed:** `ToolInput` declares `local syncHook` before `useTool`; `useTool` calls `syncHook()` first, and `syncHook = sync` is set after `sync`.
- **Verified:** `test_map_pass8_round2` 3 pass (source + headless swap with no signal); existing `test_map_pass7_round4` passes.
- **New problems:** Every tap now runs the full shield, lantern and spyglass sync; a Play check should confirm the spyglass tap response frame is not slower.

### Round 3

- **Roasted:** `DeepWell` pull results had no collection, so when `getState` failed after a bulk or single pull the client fallback kept the old collection list.
- **Fixed:** `DeepWell.pull` sets `r.collection = p.collection` and `pullMany` includes `collection = p.collection`; `DeepWellClient` single and bulk fallbacks use `result.collection or state.collection`.
- **Verified:** `test_map_pass8_round3` 3 pass (source + headless bulk fallback); existing `test_map_pass7_round13` passes.
- **New problems:** None new; the fallback still trusts the result table when `getState` is down, so a Play check should confirm the collection list updates on a failed state call.

### Round 4

- **Roasted:** A failed refusal refresh had no retry timer, so balance, pity and collection stayed stale until the next action.
- **Fixed:** `retryRefresh()` keeps a `refreshToken`, waits 1 s, re-invokes `getState` and applies the result; single and bulk refusal branches call it when the first refresh fails.
- **Verified:** `test_map_pass8_round4` 3 pass (source + headless retry); existing `test_map_pass7_round14` passes.
- **New problems:** The retry runs once; if the second `getState` also fails state stays stale until the next action; carry to pass 9 as a longer backoff or poll.

### Round 5

- **Roasted:** `UltimateCinema.finish` restored only the captured camera, so a swap between the last RenderStepped and finish was not bound before restore.
- **Fixed:** `finish` calls `bindLiveCamera()` before restoring the active camera's type and CFrame.
- **Verified:** `test_map_pass8_round5` 3 pass (source + headless late swap); existing `test_map_pass7_round18` passes.
- **New problems:** None new; a Play check should confirm the camera type and CFrame return after a tap that skips the cinematic on its first frame.

### Round 6

- **Roasted:** Creature kind aliases were copied in `CreatureLife`, `CreatureShells` and `CreatureIdle`, so one kind could drift between server and client.
- **Fixed:** Added `src/shared/CreatureKinds.luau` with `ALIASES` and `slug`; all three modules require `ReplicatedStorage.Shared.CreatureKinds` and use `CreatureKinds.ALIASES`. The three headless shims and old source assertions now read the shared table.
- **Verified:** `test_map_pass8_round6` 3 pass (source + headless shared module); existing `test_map_pass5_round10`, `test_map_pass5_round11`, `test_map_pass5_round12`, `test_map_pass6_round5`, `test_map_pass7_round10`, `test_creature_mind` and `test_round12_audit` pass.
- **New problems:** The new shared module must be in the Studio place through Rojo; a Play check should confirm the three creature modules load with no `Shared.CreatureKinds` wait.

### Round 7

- **Roasted:** `DeepWell.addDust` captured `pcall`'s `ok` as the balance, so the no-profile branch returned 0 on success and the profile branch stored the boolean from `Wallet.add` as `p.dust`, treating a refused add as paid.
- **Fixed:** Both branches capture `callOk, added, balance`; `added == false` is refused, the profile branch keeps `p.dust` and falls back to `walletShards`, and the no-profile branch falls back to `Wallet.balance`.
- **Verified:** `test_map_pass8_round7` 3 pass (source + headless no-profile and refused profile add); existing `test_map_pass4_round7` and `test_map_pass7_round12` pass.
- **New problems:** None new; a Play check should confirm a seam Shard payout with no Deep Well profile still shows the wallet balance.

### Round 8

- **Roasted:** `NpcTalk.start` had no started guard, so a second call reused each existing prompt and connected another `Triggered` handler, doubling lines and close presses.
- **Fixed:** `NpcTalk.start` checks `started`, returns the cached `NpcTalk.dressed` count, and sets `NpcTalk.dressed = dressed` before returning.
- **Verified:** `test_map_pass8_round8` 3 pass; existing `test_talk_box` passes.
- **New problems:** The guard also means a model added after the first `start` is never dressed; carry to pass 9 as a `DescendantAdded` scan or a rescan design.

### Round 9

- **Roasted:** `NpcTalk`'s local `last` table was keyed by player and never cleared on `PlayerRemoving`, so the server kept one entry per player who ever talked.
- **Fixed:** `NpcTalk.start` connects `Players.PlayerRemoving` and clears `last[player]`.
- **Verified:** `test_map_pass8_round9` 3 pass.
- **New problems:** None new; a Studio session log should confirm the handler fires on leave and the next player starts with a clean click memory.

### Round 10

- **Roasted:** `GuidanceHud` panels were fixed 566 wide and the field guide fixed 250 high at y 360, so they overflowed a 320 x 568 phone and the guide ran past the screen bottom.
- **Fixed:** Added `layout()` clamping width to `min(566, max(280, viewport.X - 24))`, guide height to `min(250, max(150, viewport.Y - 372))` and guide lines height; added guarded `bindCamera()` for `ViewportSize` and `CurrentCamera` with disconnect.
- **Verified:** `test_map_pass8_round10` 3 pass.
- **New problems:** On a 320 px phone the `WalletHud` rows at x 118 to 308 and y 196 to 322 still overlap the quest panel at y 214 to 310; carry to pass 9.

### Round 11

- **Roasted:** `BagClient` connected `workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize")` directly at load, so a nil camera errors and a camera swap leaves the bag bound to the old viewport.
- **Fixed:** Replaced the listener with guarded `bindCamera()`, disconnect of the old camera connection, a `CurrentCamera` hook and `fitWidth()` at bind.
- **Verified:** `test_map_pass8_round11` 3 pass.
- **New problems:** None new; a Play check should confirm opening the bag after a respawn or camera swap keeps the 296 px phone width.

### Round 12

- **Roasted:** `HudClient.wirePops` still listed `MAP` after the button became `RIDE`, so RIDE got no pop animation.
- **Fixed:** The wire list is now `BAG, GEMS, PARTY, RIDE, SHOP, SET`.
- **Verified:** `test_map_pass8_round12` 3 pass; existing `test_ui_contract` passes.
- **New problems:** None new; a Play check should confirm the RIDE button pops and opens the map on a phone tap.

### Round 13

- **Roasted:** `CuttingHouse.gradeNameFor` defaulted to `I` when `gradeName` was missing, ignoring a numeric `core.grade`, so a grade 2 to 5 core paid as grade I.
- **Fixed:** When `gradeName` is missing or empty, the grade letter comes from `letters[math.clamp(math.floor(tonumber(core and core.grade) or 1), 1, #letters)]`.
- **Verified:** `test_map_pass8_round13` 3 pass (source + headless numeric grades and rates).
- **New problems:** None new; a Play check should confirm a numeric-grade core from the mine pays its real grade at the bench.

### Round 14

- **Roasted:** `CuttingHouse.sellAll` returned `false, "no cores"` whenever the first `cut` failed, hiding `wallet refused` or `no rate`.
- **Fixed:** `sellAll` keeps `local reason = "no cores"`, captures `why` from `CuttingHouse.cut` and returns `false, reason`; an empty bag still says `no cores`.
- **Verified:** `test_map_pass8_round14` 3 pass (source + headless wallet refusal and empty/normal sell); existing `test_map_pass5_round2` passes.
- **New problems:** A partial sell that cuts N cores then refuses still returns `true, "Sold N cores"` and hides the later refusal; carry to pass 9.

### Round 15

- **Roasted:** `Claim.setPendingText` cleared the sign and prompt but never reset `Claim_Pending`, so the HUD chip stayed on the last amount after collect.
- **Fixed:** The else branch finds the online owner and sets `Claim_Pending` to 0.
- **Verified:** `test_map_pass8_round15` 3 pass (source + headless collect clearing the chip); existing `test_map_pass6_round17` and `test_map_pass7_round11` pass.
- **New problems:** None new; a Play check should confirm the quest panel chip disappears on the collect frame.

### Round 16

- **Roasted:** `Claim.onPlayerAdded` replaced `plot.pending` with the offline share, so pending kept from a failed trickle was lost on rejoin.
- **Fixed:** Pending is now `math.min((plot.pending or 0) + min(Claim.OFFLINE_CAP, ago) / 60 * plot.rate, plot.rate * (Claim.OFFLINE_CAP / 60))`.
- **Verified:** `test_map_pass8_round16` 3 pass; existing `test_map_pass2_round15` updated to the new add formula and passes.
- **New problems:** None new; a Play check should confirm pending from a refused trickle plus an 8-hour offline share stays capped at 8 hours.

### Round 17

- **Roasted:** `ServerGuard.deaths` and `ServerGuard.fixes` were keyed by player and never cleared on `PlayerRemoving`, so the tables grew for the server lifetime.
- **Fixed:** `Guard.start` connects `Players.PlayerRemoving` and clears both `deaths[player]` and `fixes[player]`.
- **Verified:** `test_map_pass8_round17` 3 pass; existing `test_map_pass2_round1` passes.
- **New problems:** None new; a Studio session log should confirm the cleanup fires and a returning player starts with zero fixes.

### Round 18

- **Roasted:** `GuidanceHud.setBeam` checked `home ~= "name"` instead of the key, so the sentinel entry made `part` the string `"name"` and `part.Parent` errored whenever the beam target changed or the beam parts were empty.
- **Fixed:** The guard is now `part ~= "name" and part.Parent`.
- **Verified:** `test_map_pass8_round18` 3 pass.
- **New problems:** None new; a Play check should confirm switching between the seam beam, the mine beam and no beam does not error and restores each part's size and transparency.

### Round 19

- **Roasted:** `RushHud`'s carry line at y 350 overlapped the `GuidanceHud` field guide button at y 320 to 352.
- **Fixed:** Carry moved to y 384, below the button (352) and above the bottom bar (518), and still below the rush announcement (302 to 344).
- **Verified:** `test_map_pass8_round19` 3 pass (reads both files' layout numbers and checks the geometry); existing `test_map_pass4_round19` passes.
- **New problems:** The carry line at y 384 sits under the open field guide panel (y 360 to 610); carry to pass 9 as a hide-with-guide or a move.

### Round 20

- **Roasted:** `DeepWellClient.tickDust` had no token, so a late old counter tick could write an older balance over a newer pull.
- **Fixed:** `tickDust` keeps `dustToken`, increments it per call and returns at the top of the loop and before the final write when the token no longer matches.
- **Verified:** `test_map_pass8_round20` 3 pass (source + headless interleaved pulls); existing `test_map_pass4_round15` passes.
- **New problems:** A cancelled tick leaves the label at its last intermediate value until the new tick finishes; the new tick starts immediately so the gap is one frame. A Play check should confirm two quick single pulls settle on the second balance.

## Close-out (plan side)

- 20 rounds attempted: rounds 1 to 20 all fixed with tests only; 0 verified-only without an edit, 0 skipped.
- 0 rounds done; 0 real Studio Play frames. Every round stays TEST ONLY until the Play proof named in its row lands.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe files were edited; no Studio work.
- Final full suite after rebase onto origin `3a42cddd`: 2168 tests, 17 skipped, 8 failures before count sync (2 mirrored count failures fixed by `maintain.py`; 6 pre-existing on that origin current and not in this pass: `BOARD-BOOFY.md` silence (`test_the_boards_are_not_silent`); 2 mining shim tests (`test_bare_hands`, `test_first_two_minutes_audit`) where origin Pickaxe pass 3 round 18 added a `PickaxeLadder` require in `PhysicalMining.luau` that their shim does not stub; 2 `test_map_pass4_round18` banner tests against `PickaxeJuiceClient.luau` changed on origin; and `test_project_tree` `HG_Beta_PlaceInfo` lookup added by origin Hollow Lanterns round 2 in `ServerGuard.luau` without a tree fixture. Pickaxe, mine and other-chat files are off-limits here, so these were not edited. The count mirror is synced by `maintain.py --write --tests 2168`.
- Merge from origin `65c26523`/`fc9cbce1`/`3a42cddd`: kept both sides on `docs/MAP-AUDIT-PASS8.md` (origin concurrent 20-round plan appended below), `docs/PROOF-LEDGER.md` (origin row 1 plus pass 8 rows 1 to 20), `plans/QUEUE-REPO.md`, `BOARD-BUFFY.md`, `docs` feeds, and `scripts/test/test_map_pass8_round1.py` (6 tests: origin 3 plus this side 3). `Save.retryPending` keeps both the origin `for player, session in pairs(sessions)` loop and this side's `session.player` ready attribute; focused tests pass.
- New problems carried to pass 9: Save retry conflict path leaves `HG_SaveState` at `retry` and does not mark conflict; refusal refresh retries only once; `NpcTalk.start` never dresses models added after the first call; `WalletHud` rows overlap the `GuidanceHud` quest panel at 320 px; `CuttingHouse.sellAll` hides a later refusal after a partial sale; `RushHud` carry line sits under an open field guide panel.

## Final QC and pass 8 report (2026-12-17)

- **Rounds:** 20 of 20 attempted on the plan side. Rounds 1 to 20 fixed with tests only; 0 rounds are done. 0 real Studio Play frames exist, so every round stays `TEST ONLY`.
- **Pass 8 tests:** all 20 files `scripts/test/test_map_pass8_round1.py` to `round20.py` ran 63 tests with the luau binary, 63 pass, 0 fail, 0 skip. Pass 9 files `scripts/test/test_map_pass9_round1.py` to `round20.py` (round 4 skipped read-only, no file) ran 56 tests, 56 pass, 0 fail, 0 skip.
- **Ledger:** `docs/PROOF-LEDGER.md` holds 20 `map pass 8` rows, all `TEST ONLY`; `proof_ledger.py --check` reads `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 252 rows` at the time of this QC.
- **Checks run:** `test_all_luau_parse` (144 src files scanned with luau-analyze, 0 syntax errors; 274 .luau files checked, 0 rejected), beta Rojo build (`rojo build default.project.json`, build ok), `maintain.py --check`, `day_page.py --check`, `queue_check.py` (QUEUE OK), `baseline.py verify` (BASELINE OK), `proof_ledger.py --check`.
- **Full suite:** 2311 tests, 8 skipped, 10 failures and 1 error after rebase onto origin `5fd3aaea`; all are pre-existing and outside pass 8: 8 `test_proof_contract` old doc hashes (`arm-carries-swing`, `creature-walk`, `lion-walk`, `lantern-up-first`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`, `board-answers`), 1 `test_save_gap` hash failure, 1 `test_standing_rules` failure (BOARD-BOOFY.md silent), and 1 import error in `test_card_render` because its optional render module cannot import here. The earlier 2286-test run had 2 count-mirror failures; `maintain.py --write --tests 2311` synced both mirrors. None of these touches a pass 8 round.
- **No prohibited file touched by this QC:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe source files. No game source was changed by this QC. No place was saved or published.
- **Next:** pass 9 plan `docs/MAP-AUDIT-PASS9.md` is on `main` with 20 rounds (rounds 1 to 3 and 5 to 20 fixed test-only, round 4 skipped because both files are Boofy read-only); pass 9 final QC is next. No pass 9 round is done.

## Concurrent pass 8 plan kept from origin 65c26523

# MAP-AUDIT-20 pass 8 plan (2026-12-17)

**Status: STARTED; NO ROUND IS DONE (round 1 fixed test-only).** Pass 7 is closed on the plan side (20 attempted rounds, all `TEST ONLY`, 0 done, 0 real Play frames). Pass 8 takes the six problems pass 7 carried plus fresh beta source faults found in this pass scan. Every round stays `TEST ONLY` until its Studio Play proof lands; no round is marked done without it.

The pass 7 named faults (promptless seam prompt, prefixed creature head fallback, moth `GlowMoth` vs `LanternMoth`) are already fixed and recorded in `docs/MAP-AUDIT-PASS7.md`; this pass does not repeat them.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `Save.retryPending` updates the live session's expected revision but leaves the player's `HG_SaveState` at `retry`, so the save badge never clears after a successful background retry. | `server/Save.luau` | code test fails one save, runs the retry worker and sees `HG_SaveState` become `ready`; Studio Play rejoin frame. |
| 2 | `UltimateCinema.finish` restores only the camera it tracked and does not call `bindLiveCamera()` first, so a swap between the last frame and finish leaves the old camera restored under a new live camera. | `client/UltimateCinema.luau` | code test swaps the camera after the last frame and finishes by tap or watchdog; Studio Play frame. |
| 3 | `Save` retry worker and `Save.flush` publish global `ready` when one pending write succeeds while another player's write is still refused. | `server/Save.luau` | code test keeps two keys pending, succeeds one and sees state stay `retry`; Studio session log. |
| 4 | `ToolInput.showSpyglass` rebases the camera only when `workspace.GetPropertyChangedSignal` exists; without that signal a camera swap during spyglass is followed only on the next toggle. | `client/ToolInput.luau` | code test swaps the camera with no signal then runs `sync()` and sees both cameras correct; Studio Play frame. |
| 5 | `DeepWellClient` ten-pull fallback on a failed `getState` keeps the old collection list with no retry, so the collection tab stays stale. | `client/DeepWellClient.luau` | code test fails `getState` once after a bulk and sees a delayed retry apply the fresh collection; Studio Play frame. |
| 6 | `DeepWellClient` refused pull and refused ten-pull refresh through `getState` has no retry when that call fails, so cost and balance stay stale until the next event. | `client/DeepWellClient.luau` | code test fails the refusal refresh and sees a delayed retry apply fresh state; Studio Play refused-pull frame. |
| 7 | `DeepWellClient.applyState` never sets `shownDust` or updates `dustChip.Visible`, so the first `DW_Shards` change ticks from 0 and the chip visibility can be stale. | `client/DeepWellClient.luau` | code test applies a state and checks `shownDust` and chip visibility; Studio Play frame. |
| 8 | `CuttingHouse.cut` ignores a refused `Wallet.add` for the seam Glimmer bonus and still prints and toasts `+N Glimmer`. | `server/CuttingHouse.luau` | code test fails the Glimmer add and sees the line and toast omit Glimmer and warn; Studio Play frame. |
| 9 | `CuttingHouse.sellAll` discards `cut`'s failure reason and always returns `no cores` when nothing sold, hiding `no rate` or `wallet refused`. | `server/CuttingHouse.luau` | code test refuses the wallet and sees `sellAll` return `wallet refused`; Studio Play frame. |
| 10 | `ToolUse.start` has no started guard, so a second call stacks the remote handler and `PlayerRemoving` watcher. | `server/ToolUse.luau` | code test calls `start()` twice and sees one handler and one watcher; Studio session log. |
| 11 | `SeamRush.start` has no started guard, so a second call stacks `PlayerRemoving` and three loops. | `server/SeamRush.luau` | code test calls `start(cavern)` twice and sees one watcher and one set of loops; Studio session log. |
| 12 | `SeamRush.giveHeavyCore` overwrites a carried core when `bankCore` refuses a full bag, orphaning the old core part and losing its bank. | `server/SeamRush.luau` | code test carries a core with a full bag, offers a second and sees the first kept unbanked; Studio Play frame. |
| 13 | `MiningService.start` sets `started = true` before `Nodes.build()` and prompt wiring, so a throw leaves the module permanently unstarted with no prompts and no regrow loop. | `server/MiningService.luau` | code test throws from `Nodes.build`, clears it and calls `start()` again and sees prompts wired and regrow running; Studio session log. |
| 14 | `CreatureShells.headPart` stem matching treats `Eye_01` or `Antenna_01` as a head before a later real head name such as `Muzzle_Left`. | `server/CreatureShells.luau` | code test with `Eye_01` and `Muzzle_Left` sees `NeckPivot` built on the muzzle; Studio Play creature frame. |
| 15 | `Claim.claim` does not clear `plot.pending`, so a plot with pending Shards from an earlier owner carries them to the new owner. | `server/Claim.luau` | code test claims a plot with stale pending and sees pending cleared and collect disabled; Studio Play frame. |
| 16 | `Hoverboard.equip` mounts a board on a dead character (`Humanoid.Health <= 0`). | `server/Hoverboard.luau` | code test equips on a dead humanoid and sees a refusal; Studio Play frame. |
| 17 | `Hoverboard.start` has no started guard, so a second call stacks `PlayerAdded` and `PlayerRemoving` watchers. | `server/Hoverboard.luau` | code test calls `start()` twice and sees one watcher; Studio session log. |
| 18 | `FallSave.start` has no started guard, so a second call connects a second `Heartbeat` step and duplicate player watchers and rescues twice. | `server/FallSave.luau` | code test calls `start()` twice and sees one step connection; Studio session log. |
| 19 | `FallSave` `CharacterAdded` clears memory after a one second wait without checking the character is still current, so a fast second respawn loses the newest ground memory. | `server/FallSave.luau` | code test respawns twice inside the wait and sees the new character's memory kept; Studio Play fast-respawn frame. |
| 20 | `Guidance.start` has no started guard, so a second call stacks `PlayerAdded`/`PlayerRemoving` handlers and two tick loops. | `server/Guidance.luau` | code test calls `start()` twice and sees one tick loop and one handler pair; Studio session log. |

## Pass 8 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.
- Each round writes its three tests first, runs them against the unfixed source to see them fail, then fixes the source and reruns them green.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: `Save.retryPending` now loops `for player, session in pairs(sessions)` and sets `player:SetAttribute("HG_SaveState", "ready")` for every session whose key matches the retried write, before returning true; a failed retry keeps the retry state. | `test_map_pass8_round1` 3 pass (written first, failed 3 of 3 on the old source); no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1

- **Roasted:** `Save.retryPending` updated the live session's `expected` and `profile.saveRevision` after a successful retry, but never touched the player's `HG_SaveState` attribute, so the badge stayed at `retry` until the next `Save.save` or publish.
- **Fixed:** `retryPending` now loops with the player key, and for each matching session sets `player:SetAttribute("HG_SaveState", "ready")` after updating the revision, before returning true.
- **Verified:** `test_map_pass8_round1` 3 pass: static guard, a successful retry clears the state, and a failed retry keeps `retry` until a later retry succeeds. The three tests were written first and all 3 failed on the old source. `test_map_pass7_round15`, `test_map_pass4_round9` and `test_map_pass6_round6` pass; `test_map_pass7_round15`'s static loop phrase was updated to `for player, session in pairs(sessions) do`.
- **New problems:** A retry for a player who already left marks nothing because the session is gone; the worker still publishes global `ready` (pass 8 round 3). A Play rejoin check should confirm the save badge clears without another save.
