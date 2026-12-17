# MAP-AUDIT-20 pass 9 plan (2026-12-17)

**Status: CLOSED ON PLAN SIDE; FINAL QC PASSED; NO ROUND IS DONE.** Pass 9 rounds 1 to 3 and 5 to 20 are fixed with tests only; round 4 is skipped because both files are Boofy's read-only files. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `Save` retry worker and `Save.flush` drop a pending write on conflict but never set the matching session unwritable or set `HG_SaveState` to `conflict`. | `server/Save.luau` | source check and headless retry with a newer stored revision; the player shows `conflict` and no further write is tried; Studio Play rejoin frame. |
| 2 | A failed refusal `getState` refresh in `DeepWellClient.retryRefresh` retries only once, so a short outage leaves balance and pity stale. | `client/DeepWellClient.luau` | headless run fails the refresh twice and sees the third try draw fresh dust and pity; Studio Play refused pull frame. |
| 3 | `NpcTalk.start` dresses models only at first start, so a person added later gets no Talk prompt or handler. | `server/NpcTalk.luau` | source check pins one idempotent `dressModel`, the initial scan and a `DescendantAdded` watcher that updates counts; Studio Play late spawn frame. |
| 4 | `WalletHud` rows overlap the `GuidanceHud` quest panel at 320 px. | `client/WalletHud.luau`, `client/GuidanceHud.luau` | SKIPPED: both are Boofy read-only files; carried to pass 10. |
| 5 | `CuttingHouse.sellAll` returns `true, "Sold N cores"` after a partial sale even when a later cut was refused, hiding the stop reason. | `server/CuttingHouse.luau` | headless sell cuts one core then refuses the next and gets `false, "Sold 1 cores, stopped: wallet refused"`; Studio Play sell frame. |
| 6 | `RushHud` carry line sits under the `GuidanceHud` field guide panel at y 384 when the guide is open. | `client/RushHud.luau` | headless run opens and closes `GuideHud.FieldGuide` and sees the carry line hide then return; Studio Play carry plus guide frame. |
| 7 | `WalletLogic.add` accepts `math.huge`, so an infinite add passes and is only lost later by normalise. | `shared/WalletLogic.luau` | headless add refuses infinity and negative infinity while whole positive adds still work; Studio Play wallet frame. |
| 8 | `Hoverboard.equip` mounts a dead character, welding and slowing a corpse. | `server/Hoverboard.luau` | source check pins `hum.Health <= 0` refusal before build and mount; Studio Play death frame. |
| 9 | `Hoverboard.start` has no started guard, so a second call replaces the remote and stacks player watchers. | `server/Hoverboard.luau` | source check pins the guard before the old remote lookup and one watcher pair; Studio session log. |
| 10 | `FallSave.start` has no started guard, so a second call connects a second Heartbeat step and duplicate watchers. | `server/FallSave.luau` | source check pins the guard before `fixStraySpawns` and one step connection; Studio session log. |
| 11 | `FallSave` `CharacterAdded` clears memory after `task.wait(1)` without checking the character is still current, so a fast second respawn loses the newest ground memory. | `server/FallSave.luau` | source check and Python wait simulation keep the newest character's memory and clear only on current char; Studio Play fast-respawn frame. |
| 12 | `DeepWellClient.applyState` never updates the dust chip text, chip visibility or `shownDust`. | `client/DeepWellClient.luau` | headless open event draws and hides the dust chip; source check pins `shownDust` update on both pull paths; Studio Play Deep Well frame. |
| 13 | `UltimateBar` tap fires during the ultimate cinema while the V key is guarded. | `client/UltimateBar.luau` | source check pins `Cinema.playing()` refusal at the top of `fire` before the remote, plus Python tap simulation; Studio Play tap frame. |
| 14 | `Claim.claim` leaves the old owner's `plot.pending` and pending sign line, so the new owner inherits stale crew Shards. | `server/Claim.luau` | source check pins pending reset and line 4 clear before `refreshShelf`; Studio Play claim frame. |
| 15 | `Claim.start` has no started guard, so a second call destroys and rebuilds `ClaimPlots` under live plots. | `server/Claim.luau` | source check pins the guard before holder rebuild and keeps pass 8 setup order; Studio session log. |
| 16 | `DeepWell.start` has no started guard, so a second call destroys live remotes and replaces control hooks. | `server/DeepWell.luau` | source check pins the guard before control and remote setup; Studio session log. |
| 17 | `CuttingHouse.cut` ignores a refused seam Glimmer add and still advertises and prints `+N Glimmer`. | `server/CuttingHouse.luau` | headless cut with refused Glimmer pays Shards but line, toast and `Cut_Result` omit Glimmer; Studio Play seam frame. |
| 18 | `TravelDoorsClient.wording` always shows the shared `TravelMessage`, hiding a per-player `BETA_TravelNote` such as save failure. | `client/TravelDoorsClient.luau` | source check pins note-first wording and Python priority simulation; Studio Play refused travel frame. |
| 19 | `ToolOwn.sync` keeps the current tool but never retires duplicate copies of that same tool. | `server/ToolOwn.luau` | source check pins `retireExtra(player, id, existing)` in the current branch and duplicate simulation; Studio Play bag frame. |
| 20 | `TalkBox.panelOpen` lists `HG_Bag`, `HG_Gems` and `HG_Shop` but not `GearGui`, so opening the gear panel with K while talking leaves the box frozen on screen. | `client/TalkBox.luau` | headless run opens a visible `GearGui` panel and sees the talk box close, clear and restore walk speed, while a closed panel leaves it open; Studio Play talk frame. |

## Pass 9 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.
- No parked chibis, mine, movement, pickaxe, `SAVE-LOCK.md`, `BOARD-BOOFY.md` or Studio work was edited.
- Each round writes its tests first, runs them against the unfixed source, then fixes the source and reruns them green.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: added `markConflict(key)`; retry worker and shutdown flush mark the matching session unwritable and set `HG_SaveState` to `conflict` before publishing. | `test_map_pass9_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `retryRefresh` schedules up to three attempts with the same token guard; success stops the retry chain. | `test_map_pass9_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: extracted idempotent `dressModel` with `HG_TalkDressed`; initial scan and `DescendantAdded` watcher dress existing and late person models. | `test_map_pass9_round3` 3 pass; no Studio Play frame. |
| 4 | SKIPPED read-only: both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy read-only files; layout overlap at 320 px stays open. | no source or test edit; no Studio Play frame. |
| 5 | FIXED test-only: partial `sellAll` returns `false, "Sold N cores, stopped: <reason>"`; normal and empty returns unchanged. | `test_map_pass9_round5` 2 pass; no Studio Play frame. |
| 6 | FIXED test-only: `RushHud` reads `GuideHud` `FieldGuide` attribute or frame visibility, binds the guide attribute change and rechecks in its 0.25 s tick; carry hides while open. | `test_map_pass9_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: `WalletLogic.add` refuses `math.huge` and `-math.huge` before `math.floor`. | `test_map_pass9_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `Board.equip` returns `false, "dead"` when `hum.Health <= 0` before building or mounting. | `test_map_pass9_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `Board.start` guards with `started` before remote replacement and watchers. | `test_map_pass9_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `FallSave.start` guards with `started` before `fixStraySpawns` and Heartbeat connection. | `test_map_pass9_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `CharacterAdded(char)` waits 1 s then returns if `player.Character ~= char` before clearing last/cool/stuck. | `test_map_pass9_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `applyState` sets `shownDust`, dust label text and chip visibility; both pull paths set `shownDust = result.dust` after `tickDust`. | `test_map_pass9_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `fire()` returns while `Cinema.playing()` before touching `HG_UltimateFire`; tap and V key share it. | `test_map_pass9_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `Claim.claim` sets `plot.pending = 0` and clears sign line 4 before `refreshShelf`. | `test_map_pass9_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `Claim.start` guards with `started` before store reset and holder rebuild. | `test_map_pass9_round16` 3 pass; `test_map_pass9_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `DeepWell.start` guards with `started` before control, remotes and player watchers. | `test_map_pass9_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: `cut` tracks `paidGlimmer` from the Wallet add result and uses it for the line, toast, `Cut_Result` and log print. | `test_map_pass9_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `wording()` returns non-empty `BETA_TravelNote` before holder `TravelMessage` and fallback. | `test_map_pass9_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `ToolOwn.sync` calls `retireExtra(player, id, existing)` in the current-tool branch. | `test_map_pass9_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `TalkBox` panels list includes `GearGui`; visible large GearGui panels close the box, closed ones do not. | `test_map_pass9_round20` 3 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1

- **Roasted:** `Save.retryPending` could return `newer profile`, and the retry worker and `Save.flush` dropped the pending snapshot and published `conflict`, but neither branch made the live session unwritable nor set `HG_SaveState` to `conflict`. The player kept a writable session and a `retry` badge until a later save discovered the conflict again.
- **Fixed:** Added `markConflict(key)`, which finds every session with that key, sets `session.writable = false` and `player:SetAttribute("HG_SaveState", "conflict")`. Both the retry worker and shutdown flush call it before `publish("conflict")`.
- **Verified:** `test_map_pass9_round1` 3 pass: helper contains the loop and attribute, both conflict branches call it before publishing, and a headless retry against a newer stored revision keeps the stored profile, sets `conflict`, and refuses the next `Save.save` without a store call. Existing `test_map_pass8_round1`, `test_map_pass7_round15` and `test_map_pass4_round9` pass.
- **New problems:** During shutdown the session may already be gone when the flush sees a conflict, so `markConflict` finds nobody to mark; the store still keeps the newer profile. A Studio rejoin check should confirm the conflict badge appears on the retry path.

### Round 2

- **Roasted:** `DeepWellClient.retryRefresh` scheduled one `getState` call after 1 s; if that call also failed, balance and pity stayed stale until the next action.
- **Fixed:** `retryRefresh` keeps its token and now runs a bounded chain of up to three attempts with `local attempt = 0` and `step()`; success returns, failure with `attempt < 3` schedules the next 1 s try, and a newer `refreshToken` cancels the chain.
- **Verified:** `test_map_pass9_round2` 3 pass: source pins the bounded helper, pass 8 phrases remain, and a headless run fails the first three `getState` calls (initial refusal refresh plus two retries) and sees the third retry draw dust 120 and pity 7/40. Existing `test_map_pass8_round4`, `test_map_pass7_round14`, `test_map_pass7_round13` and `test_map_pass4_round15` pass.
- **New problems:** A `getState` outage longer than three tries still leaves the HUD stale until the next pull; the three tries cover a short network or remote hiccup only. A Play check should confirm a refused pull during a brief server error catches up.

### Round 3

- **Roasted:** After pass 8 added the `started` guard, `NpcTalk.start` scanned `workspace:GetDescendants()` once. Any person model streamed in or added by a later system got no `HG_TalkPrompt`, no `HG_LastLine` and no `Triggered` handler.
- **Fixed:** Extracted the existing dressing body into idempotent `dressModel(model)` guarded by `HG_TalkDressed`; the first scan calls it and `workspace.DescendantAdded` calls it for a new `Model` or the parent of a new descendant. The watcher updates `HG_TalkPrompts`, `HG_TalkClosed` and `NpcTalk.dressed`.
- **Verified:** `test_map_pass9_round3` 3 pass: helper order and idempotence, watcher counts and attributes, and existing `test_map_pass8_round8`, `test_map_pass8_round9` and `test_talk_box` pass. `test_map_pass8_round9`'s indentation-pinned click-memory phrase was updated from six to five tabs after the body moved into the helper; no behavior changed.
- **New problems:** `workspace.DescendantAdded` fires for every new part in the map, so `dressModel` runs `isPerson` on each part's parent; it is a cheap check and exits early, but a Studio session log should confirm no stray prompt appears on player characters or non-person models.

### Round 4 (SKIPPED)

- **Roasted:** At 320 px, `WalletHud` rows (x 118 to 308, y 196 to 322) overlap the `GuidanceHud` quest panel (x 12 to 308, y 214 to 310), so both panels write over each other.
- **Fixed:** No edit. Both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy's read-only files, and this pass must not touch them.
- **Verified:** Geometry recomputed from the current files; overlap persists as described. No test file and no source edit were made for this round.
- **New problems:** Carried to pass 10 carry list and `plans/QUEUE-REPO.md`: Boofy or the owner must choose which HUD moves (or collapses) at 320 px; no repo-side change is allowed here.

### Round 5

- **Roasted:** `CuttingHouse.sellAll` looped until the cap or an empty bag. When a later `cut` failed after at least one success, `sold > 0` skipped the `sold == 0` return and the function returned `true, "Sold N cores"`, hiding the `wallet refused` or `no rate` stop reason.
- **Fixed:** Added `if reason ~= "no cores" and sold > 0 then return false, string.format("Sold %d cores, stopped: %s", sold, reason) end` before the normal success return. Empty bag still returns `false, "no cores"`; cap-limited complete sales still return `true, "Sold N cores"`.
- **Verified:** `test_map_pass9_round5` 2 pass: source pins the partial branch and old return strings; a headless two-core sell refuses the second cut after the wallet reaches 12 Shards and returns `false, "Sold 1 cores, stopped: wallet refused"` with one core left. Existing `test_map_pass8_round14` and `test_map_pass5_round2` pass.
- **New problems:** The partial return is now `false`, so a caller that treats `false` as "nothing sold" should show the returned message instead of a generic failure; a Play check on the SELL ALL tap should confirm the player sees the stop text.

### Round 6

- **Roasted:** Pass 8 moved the RushHud carry line from y 350 to y 384 to clear the field guide button, but at 320 px the open `GuidanceHud` field guide panel starts at y 360 with height up to 250, so the panel covers the carry line.
- **Fixed:** Added `guideOpen()` reading `playerGui.GuideHud` `FieldGuide` attribute or `FieldGuide.Visible`, cached `lastGuideOpen`, and connected `watchGuide()` to the guide's `FieldGuide` attribute signal plus a recheck in the 0.25 s tick. `refresh` computes `local showCarry = hasCore and not blocked` and only shows the text when unblocked.
- **Verified:** `test_map_pass9_round6` 3 pass: source checks guide detection, watcher and loop; a headless run with a GuideHud present hides the carry line when the guide opens and restores it when the guide closes. Existing `test_map_pass8_round19`, `test_map_pass4_round19` and `test_round6_audit` pass (the audit phrase now reads `local showCarry = hasCore and not blocked` and `if showCarry ~= lastCarry then`).
- **New problems:** If `GuideHud` is created after RushHud and never sets the attribute signal, the 0.25 s loop still catches the change; a Play check should confirm the carry line does not flash under the open guide during a tick.

### Round 7

- **Roasted:** `WalletLogic.spend` already rejected `math.huge` and `-math.huge`, but `WalletLogic.add` checked only `type`, NaN and `<= 0`. `math.huge > 0`, so `add` returned true with `math.floor(math.huge)` and corrupted the balance until a later normalise dropped it.
- **Fixed:** Split the add guard into a type/NaN check and `if amount <= 0 or amount == math.huge or amount == -math.huge then return false, wallet[kind] or 0 end` before `math.floor`.
- **Verified:** `test_map_pass9_round7` 3 pass: source pins the new guard before floor, and headless add refuses infinity, negative infinity, NaN, negative and zero while 5.9 adds 5. Existing `test_map_pass5_round16` and `test_map_pass4_round15` pass.
- **New problems:** Other shared helpers that floor amounts, such as direct wallet writers on the server, still rely on callers not sending infinity; a scan for `math.floor` on wallet amounts is a pass 10 candidate.

### Round 8

- **Roasted:** `Board.equip` checked only that the character had a `HumanoidRootPart` and `Humanoid`, not that the humanoid was alive. A dead player could mount, weld a board to the corpse, and have WalkSpeed and JumpPower overwritten before respawn.
- **Fixed:** Added `if hum.Health <= 0 then return false, "dead" end` after the character part check and before the riding check and board build.
- **Verified:** `test_map_pass9_round8` 3 pass: dead refusal occurs before build, before the already-riding branch, once; alive mounting strings remain. Existing `test_map_pass2_round11` and `test_map_pass2_round19` pass.
- **New problems:** A character that dies in the frames between the health check and `build` can still be mounted; respawn cleanup drops the board, so the window is one frame. A Play check on death while tapping RIDE is a pass 10 candidate.

### Round 9

- **Roasted:** `Board.start` destroyed and recreated `HGBoard` and connected new `PlayerAdded`/`PlayerRemoving` handlers every call, so a second start stacked watchers and replaced the live remote with a fresh `riding` closure reference preserved but doubled cleanup calls.
- **Fixed:** Added `local started = false` before `Board.start` and an early `if started then return end` followed by `started = true` at the top, before the old remote lookup.
- **Verified:** `test_map_pass9_round9` 3 pass: guard position, one watcher pair, exact `player.CharacterAdded:Connect(function()` phrase preserved; existing `test_map_pass2_round19` and `test_map_pass2_round11` pass.
- **New problems:** Because the guard returns before checking an old `HGBoard` remote, a second start in a dirty environment leaves any stale remote in place; in the normal server start it is absent. Session log confirmation is enough.

### Round 10

- **Roasted:** `FallSave.start` had no guard; a second call connected another `RunService.Heartbeat:Connect(step)` and another set of `CharacterAdded` and removal handlers, so a fall could rescue twice and stray spawn fixes ran again.
- **Fixed:** Added `local started = false` and an early return with `started = true` at the top of `FallSave.start` before `fixStraySpawns()` and Heartbeat.
- **Verified:** `test_map_pass9_round10` 3 pass: guard position, one Heartbeat and watcher pair; existing `test_map_pass2_round13` phrases remain and pass.
- **New problems:** None new; a Studio session log should confirm the second start is a no-op.

### Round 11

- **Roasted:** The `CharacterAdded` handler waited 1 s and then unconditionally cleared `last`, `cool` and `stuck` for the player. If the player respawned again inside that second, the first wait cleared the newest character's memory and the second wait cleared again.
- **Fixed:** The handler now takes `function(char)`, waits 1 s, and returns when `player.Character ~= char` before clearing `last`, `cool` and `stuck`.
- **Verified:** `test_map_pass9_round11` 3 pass: handler captures char, guard is between the wait and the clears, latest character still clears all three, and a Python simulation confirms a stale wait leaves current memory intact. Existing `test_map_pass2_13` and other FallSave tests pass.
- **New problems:** A `CharacterAdded` handler from a previous start could still fire if `FallSave.start` were called before this pass's guard existed; the new round 10 guard prevents new duplicates. A Play fast-respawn check should confirm ground memory follows the newest body.

### Round 12

- **Roasted:** `DeepWellClient.applyState` drew the banner balance and pity from state but never touched the dust chip text or visibility or `shownDust`. Opening the Deep Well with an existing balance left the chip hidden until a `DW_Shards` attribute change, and the first pulse animation could start from 0 instead of the shown balance.
- **Fixed:** `applyState` now derives `local dust = s.dust or 0`, sets `shownDust = dust`, sets `dustLabel.Text = string.format("%d SHARDS", dust)` and `dustChip.Visible = (math.floor(dust) > 0)`. Both successful pull paths set `shownDust = result.dust` after `tickDust(before, result.dust)`.
- **Verified:** `test_map_pass9_round12` 3 pass: source checks apply state fields and both shownDust updates; a headless open event with dust 500 then 0 draws and hides the chip. Existing `test_map_pass8_round20`, `test_map_pass7_13` and `test_map_pass4_15` pass.
- **New problems:** If `DW_Shards` changes while a tick is running, the existing token cancels the old tick and starts from `shownDust`; with `applyState` now updating it, the pulse start point is current. A Play check should confirm the chip appears immediately on opening with banked Shards.

### Round 13

- **Roasted:** `UltimateBar` guarded only `input.KeyCode == Enum.KeyCode.V` with `not Cinema.playing()`. A tap on the bar called `fire()` directly and asked the server to fire again while the cinematic was still playing.
- **Fixed:** `fire()` now returns early when `Cinema.playing()` is true, before it looks up `HG_UltimateFire`; the V key keeps its existing guard.
- **Verified:** `test_map_pass9_round13` 3 pass: source pins the guard before the remote lookup and the single `remote:FireServer()`, `test_ultimate.py` still finds `press.Activated:Connect(fire)`, and the Python tap simulation blocks during cinema and fires after. Existing `test_map_pass9_round13` neighbors pass.
- **New problems:** The server still owns ultimate validation and may refuse a second fire; the client guard stops the tap packet, and a Play check should confirm no second server request during the cinematic.

### Round 14

- **Roasted:** `Claim.claim` set the new owner and refreshed the shelf and trickle line but left the old `plot.pending` value untouched. A plot claimed after the previous owner left pending crew Shards carried that pending into the new owner's tick and could show it on the sign or HUD.
- **Fixed:** `Claim.claim` now sets `plot.pending = 0` and calls `setLine(plot.sign, 4, "", nil)` after recording the new owner and before `refreshShelf(plot)`; `refreshShelf` can still write the new owner's girl line.
- **Verified:** `test_map_pass9_round14` 3 pass: source order and Python claim simulation confirm pending resets to 0 and line 4 clears. Existing Claim tests (`test_map_pass8_round15`, `test_map_pass8_round16`, `test_map_pass7_round11`, `test_map_pass6_round17`, `test_map_pass2_round14`) pass.
- **New problems:** `Claim.claim` does not call `setPendingText(plot)` after resetting pending; it sets `Claim_Pending` to 0 and disables collectPrompt, so a collect prompt left enabled is cleared, but a `setPendingText` call is the one path that clears all three consistently. A Play claim-after-collect check is a pass 10 candidate.

### Round 15

- **Roasted:** `Claim.start` had no guard. A second call reset `store`, destroyed `ClaimPlots` and rebuilt every plot, dropping live `plots` and `byPlayer` references while players still held plots.
- **Fixed:** Added `local started = false` before `Claim.start` and an early return with `started = true` at the top, before `store = nil`.
- **Verified:** `test_map_pass9_round15` 3 pass: guard before store and holder rebuild, pass 8 setup order still holds, one holder lookup. Existing `test_map_pass2_round14`, `test_map_pass2_round15`, `test_map_pass8_round16` pass.
- **New problems:** None new; a Studio session log should confirm a second start logs nothing new and keeps existing plots.

### Round 16

- **Roasted:** `DeepWell.start` had no guard. A second call destroyed `DeepWellRemotes` and remade the remotes, control hook and player watchers, dropping live remote connections for players already in the well.
- **Fixed:** Added `local started = false` before `DeepWell.start` and an early return with `started = true` at the top before the `DeepWellControl` block and remote teardown.
- **Verified:** `test_map_pass9_round16` 3 pass: guard position before control and remote creation, setup phrases remain; existing `test_map_pass4_round6`, `test_map_pass4_round7`, `test_map_pass4_round8` pass.
- **New problems:** None new; a Studio session log should confirm the second start is a no-op.

### Round 17

- **Roasted:** `CuttingHouse.cut` ignored the boolean result of `Wallet_.add(player, "glimmer", ...)` and built the line from the requested `glimmer` value, so a refused Glimmer add still toasted and showed `+N Glimmer` and printed the requested amount.
- **Fixed:** Added `local paidGlimmer = 0`, captured `okGlimmer, afterGlimmer` from the Wallet add, set `paidGlimmer = glimmer` only on success, used `paidGlimmer` in the line and print, and kept `_ = afterGlimmer` to silence the unused value.
- **Verified:** `test_map_pass9_round17` 3 pass: source checks paidGlimmer gating and print update; headless refused-Glimmer cut pays 12 Shards and omits Glimmer from line, toast and `Cut_Result`, while normal seam cut still pays and advertises 3 Glimmer. Existing `test_map_pass5_round15`, `test_map_pass5_round2`, `test_map_pass8_round13` and `test_map_pass8_round14` pass.
- **New problems:** A refused Glimmer add leaves the Shard payout and core cut intact with no Glimmer; that is the chosen smallest behavior and needs a Play seam-cut check with a refused Glimmer path to confirm no error toast.

### Round 18

- **Roasted:** `TravelDoorsClient.wording()` read only `HG_TravelDoors.TravelMessage`, which is the shared Config message. The server's per-player `BETA_TravelNote` (for example the save-failed message) was ignored, so the client could show the generic route message when a save refusal was the real reason.
- **Fixed:** `wording()` now reads `player:GetAttribute("BETA_TravelNote")` first and returns a non-empty string; otherwise it keeps the holder `TravelMessage` then `FALLBACK` path.
- **Verified:** `test_map_pass9_round18` 3 pass: source order and Python priority simulation; existing `test_map_pass3_round15`, `test_map_pass5_round14`, `test_map_pass7_round3` pass.
- **New problems:** `BETA_TravelNote` is only updated by server `say()` on a refusal path; a Play check should confirm a save-failure refusal shows the save note and a normal success does not leave an old note on screen.

### Round 19

- **Roasted:** `ToolOwn.sync` called `retireExtra` on the rebuild and unwanted branches, but when the current tool was already correct it only kept it and inserted its line. Duplicate copies of the same tool (for example a second current-tier pickaxe in the bag or hand) were never retired.
- **Fixed:** Added `retiredTotal += retireExtra(player, id, existing)` in the `if current then` branch after `tool = existing` and before inserting the line, so the kept copy stays and duplicates retire.
- **Verified:** `test_map_pass9_round19` 3 pass: source checks all three retirement paths and the duplicate simulation; existing `test_r6_audit_round14`, `test_pickaxe_tier_templates` and `test_first_two_minutes_audit` source checks pass.
- **New problems:** Retiring duplicates on every sync can run on repeated sync calls; `retireExtra` skips non-matching tools and names retired copies with `_retired_`, so repeated syncs do not retire the kept copy. A Play check should confirm a duplicate pickaxe leaves the hand on the next sync.

### Round 20

- **Roasted:** `TalkBox.panelOpen` checked `HG_Bag`, `HG_Gems`, `HG_Shop` and FieldBag, so a player who opened the Gear panel (K) while talking kept the talk box visible under the gear panel; the box could stay frozen and overlap the gear controls until another panel opened or time expired.
- **Fixed:** Added `"GearGui"` to the `panels` list in `TalkBox.luau`. The existing visible large-child check handles `GearGui`'s `panel.Visible`, so an open Gear panel closes the talk box and gives walk speed back, while a closed panel with `panel.Visible = false` leaves it alone.
- **Verified:** `test_map_pass9_round20` 3 pass: source list and guard order; headless run opens a visible GearGui panel, sees the box hide and clear while walk returns, then closes the panel and sees a new talk open normally. Existing old assertions in `test_map_pass4_round5` and `test_talk_box` were updated to the new list phrase; both pass.
- **New problems:** The panel scan checks `child.Visible and child.AbsoluteSize.Y > 200` without checking the parent ScreenGui `Enabled`; for GearGui the panel itself is hidden when closed, so this is safe here. A Play check should confirm a closed gear panel never blocks talking.

## Close-out (plan side)

- 20 rounds attempted: rounds 1 to 3 and 5 to 20 fixed with tests only (19 rounds, 56 pass 9 tests), round 4 skipped because both files are Boofy read-only.
- 0 rounds done; 0 real Studio Play frames. Every fixed round stays `TEST ONLY` until the Play proof named in its row lands.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe files were edited; no Studio work. `server/Guidance.luau` was deliberately not edited because `test_auto_pull.READ_ONLY` lists it; the planned Guidance guard was replaced with the fresh `UltimateBar` tap guard in round 13.
- Old test assertions updated for changed source phrases only: `scripts/test/test_map_pass4_round5.py` and `scripts/test/test_talk_box.py` (`panels` list now includes `GearGui`), `scripts/test/test_map_pass8_round9.py` (indentation of the click-memory phrase in the moved `NpcTalk` body), and `scripts/test/test_round6_audit.py` (carry visibility now `showCarry`).
- Full suite after rebase onto origin main (including movement audit pass 6 and the day-cycle test update) and count sync: 2268 tests, 17 skipped, 1 pre-existing failure not in this pass: `BOARD-BOOFY.md` silence (`test_the_boards_are_not_silent`). Earlier origin failures (2 mining shim tests, 2 `PickaxeJuiceClient` banner tests, `HG_Beta_PlaceInfo` tree name, the `CaveLight` day-cycle test) pass on the rebased origin. The remaining failure was not edited because `BOARD-BOOFY.md` is off-limits here. The count mirror is synced by `maintain.py --write --tests 2268`.
- No source files outside `projects/hidden-gems-beta/src` were edited; only the 15 beta source files listed in the round table were changed, plus tests, docs, `README.md`, `projects/hidden-gems/progress.json` and `plans/QUEUE-REPO.md`.
- New problems carried to pass 10: `WalletHud`/`GuidanceHud` 320 px overlap (Boofy read-only, round 4); `Save.flush` conflict mark finds no session after leave; `DeepWellClient` refresh gives up after three tries on a longer outage; `Hoverboard.equip` has a one-frame death race between health check and build; `Claim.claim` does not call `setPendingText` after pending reset; `CuttingHouse.cut` refund/print path for a refused Glimmer needs a Play seam check; `ToolOwn.sync` duplicate retirement needs a Play hand check; `TalkBox.panelOpen` ignores ScreenGui `Enabled` on other panels.

## Final QC and pass 9 report (2026-12-17)

- **Rounds:** 20 of 20 attempted on the plan side. Rounds 1 to 3 and 5 to 20 fixed with tests only; round 4 skipped because `WalletHud.luau` and `GuidanceHud.luau` are Boofy read-only files. 0 rounds are done. 0 real Studio Play frames exist, so every round stays `TEST ONLY`.
- **Pass 9 tests:** all 19 files `scripts/test/test_map_pass9_round1.py` to `round20.py` (no round 4 file) ran 56 tests with the luau binary, 56 pass, 0 fail, 0 skip.
- **Ledger:** `docs/PROOF-LEDGER.md` holds 20 `map pass 9` rows, all `TEST ONLY` (round 4 `SKIPPED`, commit `none`); `proof_ledger.py --check` reads `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 252 rows` at the time of this QC.
- **Checks run:** `test_all_luau_parse` (144 src files scanned with luau-analyze, 0 syntax errors; 274 .luau files checked, 0 rejected), beta Rojo build (`rojo build default.project.json`, build ok), `maintain.py --check --tests 2311`, `day_page.py --check`, `queue_check.py` (QUEUE OK), `baseline.py verify` (BASELINE OK), `proof_ledger.py --check`.
- **Full suite:** 2311 tests, 8 skipped, 10 failures and 1 error on origin `6b5f9078`; all are pre-existing and outside pass 9: 8 `test_proof_contract` old doc hashes (`arm-carries-swing`, `creature-walk`, `lion-walk`, `lantern-up-first`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`, `board-answers`), 1 `test_save_gap` hash failure, 1 `test_standing_rules` failure (BOARD-BOOFY.md silent), and 1 import error in `test_card_render` because its optional render module cannot import here. None of these touches a pass 9 round.
- **No prohibited file touched by this QC:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, `SAVE-LOCK.md`, movement or pickaxe source files. No game source was changed by this QC. No place was saved or published; `SAVE-LOCK.md` is held by PARTNER (Buffy) for map round 12 and was not touched.
- **Read-only record:** prior pass 8 commit `180ace49` changed three files on the read-only list (`GuidanceHud.luau`, `BagClient.luau`, `HudClient.luau`). This QC does not revert it; the breach is recorded on `BOARD-BUFFY.md` and `BOARD-BOOFY.md` for Boofy and Master to decide whether those edits stay. The 320 px `WalletHud`/`GuidanceHud` overlap (round 4) is logged on `BOARD-BOOFY.md` for Boofy.
- **Next:** pass 10 plan `docs/MAP-AUDIT-PASS10.md` with 20 fresh rounds that do not repeat passes 6 to 9 findings. No pass 10 round is done.
