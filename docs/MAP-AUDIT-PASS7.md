# MAP-AUDIT-20 pass 7 plan (2026-12-16)

**Status: STARTED; NO ROUND IS DONE.** Pass 6 closed on the plan side at 20 attempted rounds: rounds 1 to 7 and 10 to 20 fixed with tests only, rounds 8 and 9 verified against upstream fixes with tests only, 0 done, 0 real Play frames. Pass 7 round 1 (Deep Well refused spend) is fixed with tests only; rounds 2 to 20 are `PLANNED`.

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
