# MAP-AUDIT-20 pass 7 plan (2026-12-16)

**Status: CLOSED ON PLAN SIDE; FINAL QC PASSED; NO ROUND IS DONE.** Pass 7 rounds 2 to 16 and 18 to 20 are fixed with tests only; round 17 is VERIFIED test-only (the `lastUse` cleanup was already in source) and now pinned by tests; round 1 was fixed earlier. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `DeepWell.pull` and `pullMany` check only that `pcall` ran, not the boolean from `Wallet.spend`, so a refused spend still grants a paid pull. | `server/DeepWell.luau` | code test refuses `Wallet.spend` and sees no roll, no count, no charge; Studio Play refused pull frame. |
| 2 | `SeamRush.bankHeld` destroys the carried core and clears `carrier` before `CoreReward`, so a full bag loses the heavy core instead of keeping it for retry. | `server/SeamRush.luau` | code test gives a full bag a banked core and sees the core kept or dropped for retry; Studio Play frame. |
| 3 | `TravelDoors.travel` proceeds with teleport even when the pre-travel save fails or returns false, risking lost progress at the jump. | `server/TravelDoors.luau` | code test fails `Save.save` and sees travel refused with the save failure named; Studio Play frame. |
| 4 | `ToolInput.showSpyglass` stores base FOV on the first camera and zooms once; a camera swap leaves the old camera zoomed and the new camera unchanged. | `client/ToolInput.luau` | code test swaps camera while spyglass is on and sees the new camera zoomed and old restored; Studio Play frame. |
| 5 | `ToolInput.sync` restores shield BaseColour only while a shield is equipped; unequipping or swapping during Blocking leaves the old handle pale. | `client/ToolInput.luau` | code test unequips a blocking shield and sees the old handle back at BaseColour; Studio Play frame. |
| 6 | `Guidance.award` skips the Shards payout when no DeepWell exists but still marks the step awarded. | `server/Guidance.luau` | code test with no well keeps the reward step unpaid and retries with a well; Studio Play frame. |
| 7 | `Guidance.award` skips the Glimmer payout when requiring Wallet fails but still marks the step awarded. | `server/Guidance.luau` | code test with Wallet missing keeps the step unpaid until Wallet loads; Studio Play frame. |
| 8 | `MiningService.start` wires existing ProximityPrompts only, so a seam model with no prompt child gets no prompt created. | `server/MiningService.luau` | code test with a promptless seam sees a prompt created and wired once; Studio Play seam prompt frame. |
| 9 | `CreatureShells.headPart` uses exact head names only, so `Head_01` or `Muzzle_Left` is skipped and its pieces do not move onto `NeckPivot`. | `server/CreatureShells.luau` | code test with prefixed head part names sees `NeckPivot` and `HeadTurn` built; Studio Play creature frame. |
| 10 | `CreatureIdle` and `CreatureShells` map moth to `GlowMoth` while `CreatureLife` maps it to `LanternMoth`, so one creature has two kind names. | `client/CreatureIdle.luau`, `server/CreatureShells.luau` | code test with a moth sees one kind name in all three modules; Studio Play moth frame. |
| 11 | `Claim.collect` accepts pending from 0.5 and floors it to 0; `DeepWell.addDust(0)` returns the same balance, so collect fails forever on that fraction. | `server/Claim.luau` | code test with pending 0.7 clears or rounds the fraction instead of failing forever; Studio Play collect frame. |
| 12 | `DeepWell.rollOnce` still reports a duplicate refund and saves the collection when the Wallet refund fails, so the player loses that refund. | `server/DeepWell.luau` | code test fails the duplicate refund and sees it kept for retry or not lost; Studio Play duplicate frame. |
| 13 | `DeepWellClient` ten pull has no fallback state when `getState` fails after a bulk, unlike the single pull, so pity and collection stay stale. | `client/DeepWellClient.luau` | code test fails `getState` after bulk and sees result dust and pity drawn; Studio Play bulk frame. |
| 14 | `DeepWellClient` ten pull refusal does not refresh state through `getState`, unlike the single pull, so the cost label and balance stay stale. | `client/DeepWellClient.luau` | code test refuses a bulk and sees fresh state applied; Studio Play refused bulk frame. |
| 15 | `Save` retry worker writes a new revision but never updates the live session's expected revision, so the next `Save.save` sees a false conflict and locks the session unwritable. | `server/Save.luau` | code test retries a pending write then saves again and sees success, not conflict; Studio Play rejoin frame. |
| 16 | `ToolUse.setFor` schedules an old delayed clear with no token, so a second use of the same tool is turned off early by the first timer. | `server/ToolUse.luau` | code test uses lantern twice and sees the second timer hold the full duration; Studio Play tool frame. |
| 17 | `ToolUse.lastUse` is keyed by player and never cleared on `PlayerRemoving`, so the table grows for the server lifetime. | `server/ToolUse.luau` | code test removes a player and sees its cooldown entry cleared; Studio session log. |
| 18 | `UltimateCinema` captures the camera at play start and writes/restores that camera only, so a camera swap during a cinematic leaves the old camera scripted and the new camera unchanged. | `client/UltimateCinema.luau` | code test swaps camera during a cinematic and sees the live camera followed and restored; Studio Play frame. |
| 19 | `SeamRush.giveHeavyCore` connects a new `Humanoid.Died` handler for every heavy core without disconnecting the old one, so repeated rushes stack handlers. | `server/SeamRush.luau` | code test gives two heavy cores on one character and sees one Died handler; Studio Play frame. |
| 20 | `Claim.payNow` returns `paid` even when `payTrickle` refused or failed, hiding unpaid plots from callers and logs. | `server/Claim.luau` | code test fails a trickle and sees the failure reported instead of `paid`; Studio Play frame. |

## Pass 7 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: DeepWell.pull and DeepWell.pullMany now capture both the pcall status and Wallet.spend's returned boolean and refuse the pull with `wallet refused` when the spend returns false; no roll, count or charge is recorded. | `test_map_pass7_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `SeamRush.bankHeld` now calls `CoreReward` before clearing the carrier; a refused bank (full bag) keeps the carrier entry, core part, speed and carry state for retry. `giveHeavyCore` refuses a second unbanked core, stores `diedConn` on the carrier, and `dropCarryPart` disconnects it. | `test_map_pass7_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: `TravelDoors.travel` now refuses the door and shows `Cfg.saveFailedMessage` when the pre-travel save pcall fails or returns false; the reason names the save failure. | `test_map_pass7_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: `ToolInput.showSpyglass` restores the old camera's base FOV on a camera swap, captures the new camera's base FOV and zooms it, and follows `workspace.CurrentCamera` through a guarded `CurrentCamera` property signal. | `test_map_pass7_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: `ToolInput` stores the shield handle, tool and base colour and restores the old handle through `restoreShield()` in `sync()` and on `CharacterRemoving`, so unequipping or swapping during Blocking restores the handle. | `test_map_pass7_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: `Guidance.award` sets `allPaid = false` and prints the missing-DeepWell reason when a Shards reward has no well, so the step stays unpaid and retries. | `test_map_pass7_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: `Guidance.award` sets `allPaid = false` and prints the missing-Wallet reason when Wallet is missing or unloadable, and remembers already-paid parts in `awardPartial`, so the step retries without double-paying. | `test_map_pass7_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `MiningService.start` creates a `MinePrompt` on the first BasePart of a seam with no prompt and wires it once with the existing `HG_MinePrompt` guard; prompt lookups are recursive so a prompt parented to a part is found. | `test_map_pass7_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `CreatureShells.isHeadName` accepts exact `HEAD_PIECES` names or a leading alphabetic stem (`Head_01`, `Muzzle_Left`, `Antenna_Left`); `headPart` and the weld loop use it. | `test_map_pass7_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `CreatureShells` and `CreatureIdle` now map moth aliases to `LanternMoth` like `CreatureLife`; `CreatureIdle` prints `none` for an empty group instead of the truthy `0 motions` line. | `test_map_pass7_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `Claim.collect` pays `math.max(1, math.floor(pending))` for a sub-Shard pending balance and `setPendingText` shows at least 1 from 0.5, so a 0.5 to 0.99 pending clears instead of failing forever. | `test_map_pass7_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `DeepWell` adds `p.refundOwed`, saves and loads it, retries owed refunds at the start of `rollOnce` through `payOwedRefund`, and adds a failed duplicate refund to it instead of losing it. | `test_map_pass7_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `DeepWellClient` ten pull now falls back to `applyState` from the bulk result (`result.dust`, cost 450, `result.pityAfter`) when `getState` fails after a successful bulk. | `test_map_pass7_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `DeepWellClient` ten-pull refusal calls `getState` and applies the fresh state before drawing the cost line, guarded by pcall. | `test_map_pass7_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `Save.retryPending` updates every matching live session's `expected` and `profile.saveRevision` after a successful retry, so the next `Save.save` does not see a false conflict. | `test_map_pass7_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `ToolUse.setFor` keeps a per-player, per-tool token in `useTokens`; a delayed clear only runs when the token still matches. `PlayerRemoving` clears both `lastUse` and `useTokens`. | `test_map_pass7_round16` 3 pass; no Studio Play frame. |
| 17 | VERIFIED test-only: source already cleared `lastUse[player]` on `PlayerRemoving`; tests now pin that cleanup and pass 7 round 16's matching `useTokens[player]` clear, and prove a removed player can use the tool again without a stale timer clearing the new use. No source edit for this round. | `test_map_pass7_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `UltimateCinema` tracks `activeCamera`, `activeType` and `activeCFrame`; `bindLiveCamera()` runs each RenderStepped to follow `workspace.CurrentCamera`, restoring the old camera and making the new camera Scriptable, and `finish` restores the active camera. | `test_map_pass7_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `SeamRush.giveHeavyCore` keeps one `Died` handler per carried core, stored as `diedConn` on the carrier entry with a character and connection guard, and `dropCarryPart` disconnects it on bank. | `test_map_pass7_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `Claim.payNow` counts `payTrickle(plot) == false`, prints the failure count and returns `failed` when any trickle failed, otherwise `paid`. | `test_map_pass7_round20` 3 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 2

- **Roasted:** `SeamRush.bankHeld` destroyed the carried core and cleared `carrier[player]` before `CoreReward`, so a full bag lost the heavy core with no retry.
- **Fixed:** `bankHeld` banks first; on a refused `CoreReward` it keeps the carrier, part, speed and carry state and returns false. Success disconnects `diedConn`, destroys the part, restores speed, drops the bank charm and returns true. `giveHeavyCore` refuses a second unbanked core and `dropCarryPart` disconnects the old handler.
- **Verified:** `test_map_pass7_round2` 3 pass (code + full bag retry + room bag); `test_map_pass4_round10` still passes.
- **New problems:** A bank refusal now leaves `Rush_Carry` on screen until the slot frees or the player dies; the heavy burden is intended for retry but a pass 8 Play check should confirm the bag-full copy tells the player what to do.

### Round 3

- **Roasted:** `TravelDoors.travel` teleported away even when the pre-travel save failed or returned false, risking lost progress at the jump.
- **Fixed:** `TravelDoors.travel` refuses travel and shows `Cfg.saveFailedMessage` when the save pcall fails or returns false; the refusal reason names `pre-travel save failed` or `pre-travel save returned false`.
- **Verified:** `test_map_pass7_round3` 3 pass; existing `test_map_pass5_round14` still passes.
- **New problems:** A refused door leaves the player at the prompt with a message; a Play check should confirm the message clears on the next second and does not stack under the prompt.

### Round 4

- **Roasted:** `ToolInput.showSpyglass` captured the base FOV from the first camera only, so a camera swap left the old camera zoomed and the new camera unzoomed.
- **Fixed:** `showSpyglass` tracks `spyglassCamera`, restores the old camera's base FOV, captures and zooms the new camera's base FOV, and follows `workspace.CurrentCamera` through a guarded property signal.
- **Verified:** `test_map_pass7_round4` 3 pass; existing `test_round5_audit` still passes.
- **New problems:** The `CurrentCamera` listener stays connected for the session; a camera swapped without a signal (`workspace.GetPropertyChangedSignal` missing) only catches up on the next spyglass toggle. Candidate pass 8 check.

### Round 5

- **Roasted:** `ToolInput.sync` restored the shield BaseColour only while a shield was equipped, so unequipping or swapping during Blocking left the old handle pale.
- **Fixed:** `ToolInput` keeps `shieldHandle`, `shieldTool` and `shieldBase`; `sync()` always calls `restoreShield()` and `CharacterRemoving` calls `showShield(false)` so the old handle returns to its base colour.
- **Verified:** `test_map_pass7_round5` 3 pass; existing `test_round5_audit` checks still pass.
- **New problems:** A shield swapped out while blocking no longer keeps `Blocking`; the new shield starts unblocked, which matches the job timer. A Play check should confirm no pale handle on a rapid 1-2 swap.

### Round 6

- **Roasted:** `Guidance.award` skipped the Shards payout when no DeepWell existed but still marked the step awarded, losing the reward forever.
- **Fixed:** `award` sets `allPaid = false`, prints `has no DeepWell for its Shards reward` and only marks the step awarded when all parts paid; a retry pays once.
- **Verified:** `test_map_pass7_round6` 3 pass; `test_first_minute_guide`, `test_map_pass2_round4` and `test_map_pass3_round1` updated to the new reward-gate phrases and mock hazards, all pass.
- **New problems:** A missing DeepWell now pauses guide advance; `test_first_minute_guide` needed DeepWell/Wallet mocks. A Play check should confirm a guide step can pause on a broken reward and resume without a stuck `Q_Reward` chip.

### Round 7

- **Roasted:** `Guidance.award` skipped the Glimmer payout when requiring Wallet failed but still marked the step awarded.
- **Fixed:** `award` sets `allPaid = false`, prints `has no Wallet for its Glimmer reward`, records partial paid parts in `awardPartial` and retries without double-paying either currency.
- **Verified:** `test_map_pass7_round7` 3 pass; existing Guidance tests pass after the phrase updates.
- **New problems:** `awardPartial` is saved with the profile only when at least one part paid; a Shards-only retry does not need it. A Play check should confirm a Wallet load failure at join does not block the first reward after Wallet loads.

### Round 8

- **Roasted:** `MiningService.start` wired only existing `ProximityPrompt` children, so a seam model with no prompt got no prompt created.
- **Fixed:** `start` creates a `MinePrompt` on the first BasePart (or the model) when none exists, names it `MinePrompt`, wires it once through the `HG_MinePrompt` guard, and all three prompt lookups are recursive so a prompt parented to a part is found.
- **Verified:** `test_map_pass7_round8` 3 pass; existing MiningService tests pass.
- **New problems:** A seam with no BasePart parents the prompt to the Model, which Roblox does not show; real map seams have a BasePart. A Play frame should confirm the created prompt appears on a promptless test seam.

### Round 9

- **Roasted:** `CreatureShells.headPart` accepted exact head names only, so `Head_01` or `Muzzle_Left` was skipped and its pieces did not move onto `NeckPivot`.
- **Fixed:** Added `isHeadName(name)` matching exact `HEAD_PIECES` or a leading alphabetic stem; `headPart` falls back to a descendant BasePart whose name matches and the weld loop uses the same test.
- **Verified:** `test_map_pass7_round9` 3 pass; existing `test_map_pass6_round4` still passes.
- **New problems:** Stem matching treats `Eye_01` as a head candidate; if a creature has no named head but has `Eye_01`, the pivot anchors on the eye. A Play check should confirm the W02/W03 creature pivots look right.

### Round 10

- **Roasted:** `CreatureIdle` and `CreatureShells` mapped moth to `GlowMoth` while `CreatureLife` mapped it to `LanternMoth`, so one creature had two kind names.
- **Fixed:** All three modules now map `moth`, `glowmoth` and `lanternmoth` to `LanternMoth`; `CreatureIdle` also prints `none` for an empty creature group instead of the truthy `0 motions` line.
- **Verified:** `test_map_pass7_round10` 3 pass; updated `test_map_pass5_round10` and `test_round12_audit` pass.
- **New problems:** The group list and alias set are duplicated in three files; a shared `CreatureKinds` module would stop drift but is outside this TEST ONLY pass.

### Round 11

- **Roasted:** `Claim.collect` accepted pending from 0.5 and floored it to 0; `DeepWell.addDust(0)` returned the same balance, so collect failed forever on a 0.5 to 0.99 pending balance.
- **Fixed:** `collect` pays `math.max(1, math.floor(pending))`; `setPendingText` shows the pending prompt from 0.5 and displays at least 1.
- **Verified:** `test_map_pass7_round11` 3 pass; existing Claim tests pass.
- **New problems:** Rounding 0.5 to 1 Shard pays up to half a Shard early; the alternative is carrying fractional dust. A Play check should confirm the `Claim_Pending` chip clears after a 0.7 collect.

### Round 12

- **Roasted:** `DeepWell.rollOnce` still saved the collection and reported the duplicate refund when the Wallet refund failed, so the player lost that refund.
- **Fixed:** `DeepWell` adds `refundOwed` to blank/save/load, pays owed refunds at the start of `rollOnce` through `payOwedRefund`, and adds a failed duplicate refund to `p.refundOwed` instead of losing it.
- **Verified:** `test_map_pass7_round12` 3 pass; existing `test_map_pass4_round7` still passes (one refund call inside `rollOnce`).
- **New problems:** Owed refunds survive saves and retry on the next paid roll; they do not pay on join without a pull. A Play check should confirm a failed Wallet add at duplicate time shows the next roll credit the owed amount.

### Round 13

- **Roasted:** `DeepWellClient` ten pull had no fallback state when `getState` failed after a bulk, so dust, pity and collection stayed stale.
- **Fixed:** The ten-pull success handler now falls back to `applyState` with `result.dust`, cost 450 and `result.pityAfter` when `getState` fails.
- **Verified:** `test_map_pass7_round13` 3 pass.
- **New problems:** The fallback keeps the pre-bulk collection list because the bulk result has no collection field; the next successful `getState` fixes it. Candidate pass 8 Play check on a failed state call after ten pull.

### Round 14

- **Roasted:** `DeepWellClient` ten-pull refusal did not refresh state through `getState`, so balance and cost labels stayed stale.
- **Fixed:** The refusal branch calls `getState`, applies the fresh state when it answers, then draws the refusal cost line; a failed refresh is caught and still shows the cost line.
- **Verified:** `test_map_pass7_round14` 3 pass.
- **New problems:** If the refusal refresh fails, the old state remains until the next poll; the client has no retry timer on this path. Candidate pass 8 follow-up.

### Round 15

- **Roasted:** `Save` retry worker wrote a new revision but never updated the live session's expected revision, so the next `Save.save` saw a false conflict and locked the session unwritable.
- **Fixed:** `Save.retryPending` updates every matching live session's `expected` and `profile.saveRevision` after the retry save succeeds.
- **Verified:** `test_map_pass7_round15` 3 pass; existing `test_map_pass4_round9` passes.
- **New problems:** After a successful background retry the player's `HG_SaveState` attribute stays `retry` until the next save or publish; a Play check should confirm the save badge clears without needing another save.

### Round 16

- **Roasted:** `ToolUse.setFor` scheduled a delayed clear with no token, so a second use of the same tool was turned off early by the first timer.
- **Fixed:** `setFor` keeps a per-player, per-tool token in `useTokens`; the delayed clear runs only when the token still matches. `PlayerRemoving` clears `lastUse` and `useTokens`.
- **Verified:** `test_map_pass7_round16` 3 pass.
- **New problems:** A removed player's old delayed clear is ignored after token cleanup, leaving its old attribute true on the discarded player table; that is harmless because the player object is gone. A Play rejoin check is still needed for the fresh body.

### Round 17

- **Roasted:** `ToolUse.lastUse` was keyed by player with no `PlayerRemoving` cleanup in the pass plan; source already cleared `lastUse[player]` on `PlayerRemoving`.
- **Fixed:** No source edit for this round. Verified the existing `lastUse[player] = nil` cleanup and pass 7 round 16's matching `useTokens[player] = nil`; tests prove the removed player's cooldown entry is cleared and an old timer cannot clear the new use.
- **Verified:** `test_map_pass7_round17` 3 pass.
- **New problems:** None new; the entry is cleared and the remaining state lives on the discarded player object.

### Round 18

- **Roasted:** `UltimateCinema` captured the camera at play start and only wrote/restored that camera, so a camera swap during a cinematic left the old camera scripted and the new camera untouched.
- **Fixed:** `Cinema.play` now tracks `activeCamera`, `activeType` and `activeCFrame`; `bindLiveCamera()` runs each RenderStepped to restore the old camera and make the live camera Scriptable, and `finish` restores the active camera to its own type and CFrame.
- **Verified:** `test_map_pass7_round18` 3 pass.
- **New problems:** A camera swap that happens after the last RenderStepped but before input/watchdog finish is not followed by `finish`; adding `bindLiveCamera()` at the top of `finish` would close that tiny gap. Candidate pass 8 round.

### Round 19

- **Roasted:** `SeamRush.giveHeavyCore` connected a new `Humanoid.Died` handler per heavy core without disconnecting the old one, so repeated rushes stacked handlers on the same character.
- **Fixed:** `giveHeavyCore` stores one `diedConn` per carrier entry with a character and connection guard; `dropCarryPart` disconnects it on bank, so a second core on the same body leaves one handler.
- **Verified:** `test_map_pass7_round19` 3 pass; existing SeamRush bank tests pass.
- **New problems:** No new fault; a Play check should confirm two rushes in one session bank the second core once on death without a double charm.

### Round 20

- **Roasted:** `Claim.payNow` returned `paid` even when `payTrickle` refused or failed, hiding unpaid plots from callers and logs.
- **Fixed:** `payNow` counts `payTrickle(plot) == false`, prints the failed plot count and returns `failed` when any failed, otherwise `paid`.
- **Verified:** `test_map_pass7_round20` 3 pass; existing `test_map_pass6_round18` passes.
- **New problems:** Callers that treat any return as success are untested here; a Play/log check should confirm the `payNow failed` line appears on a refused trickle and nothing assumes `paid`.

## Close-out (plan side)

- 20 rounds attempted: round 1 fixed in the earlier pass; rounds 2 to 16 and 18 to 20 fixed with tests only; round 17 VERIFIED test-only with no source edit.
- 0 rounds done; 0 real Studio Play frames. Every round stays TEST ONLY until the Play proof named in its row lands.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe files were edited.
- New problems carried to pass 8: Save retry leaves `HG_SaveState` at `retry` until the next save/publish (round 15); a `CurrentCamera` swap without the signal only catches up on the next spyglass toggle (round 4); bulk fallback keeps the old collection list until `getState` answers (round 13); refusal refresh has no retry timer (round 14); UltimateCinema does not bind the live camera inside `finish` if a swap lands between the last frame and finish (round 18); moth/bat/crab kind names remain duplicated across three files (round 10).

## Final QC and pass 7 report (2026-12-17)

- **Rounds:** 20 of 20 attempted on the plan side. Rounds 1 to 16 and 18 to 20 fixed with tests only; round 17 verified test-only with no source edit. 0 rounds are done. 0 real Studio Play frames exist, so every round stays `TEST ONLY`.
- **Pass 7 tests:** all 20 files `scripts/test/test_map_pass7_round1.py` to `round20.py` ran 60 tests, 60 pass, 0 fail, 0 skip.
- **Ledger:** `docs/PROOF-LEDGER.md` holds 20 `map pass 7` rows, all `TEST ONLY`; `proof_ledger.py --check` reads `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 187 rows` at the time of this QC.
- **Merge drift fixed in test mocks:** origin/main commit `307ee5df` (LUAU-LSP Batch 5) changed `MiningService` to read Shared through `WaitForChild`; the ReplicatedStorage mocks in `test_map_pass6_round2.py` (also used by pass 7 round 8), `test_map_pass5_round6.py`, `test_map_pass5_round7.py` and `test_map_pass5_round9.py` now provide `WaitForChild`. Origin/main commit `71b3e491` (Hollow Lanterns round 1) added the Backpack `inBag` guard to `PickaxeClient.refresh`; `test_map_pass3_round20.py` now mocks `player:FindFirstChildOfClass` and pins the new `not inBag` notice line. These are test-only mock updates; no game source was changed by this QC.
- **Checks run:** `test_all_luau_parse` (142 src files scanned, 0 syntax errors; 274 .luau files checked, 0 rejected), beta Rojo build (`rojo build default.project.json`, build ok), `maintain.py --check`, `day_page.py --check`, `queue_check.py` (QUEUE OK), `baseline.py verify` (BASELINE OK), `proof_ledger.py --check`.
- **Known failures outside pass 7:** the full suite keeps 8 `test_proof_contract` failures for old doc hashes (`arm-carries-swing`, `board-answers`, `creature-walk`, `lantern-up-first`, `lion-walk`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`), 1 `test_save_gap` hash failure (BETA v300 `30fd8b5`), 1 `test_standing_rules` failure (BOARD-BOOFY.md silent), and 1 import error in `test_card_render` because its optional render module cannot import here. None of these touches a pass 7 round.
- **No prohibited file touched:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe source files. No place was saved or published.
- **Next:** pass 8 plan `docs/MAP-AUDIT-PASS8.md` takes the 6 carried problems plus fresh beta source faults found in the pass 7 scan.
