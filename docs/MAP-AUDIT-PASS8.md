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
