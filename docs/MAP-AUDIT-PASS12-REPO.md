# MAP-AUDIT-20 pass 12 repo plan and record (2026-12-17)

**Status: PASS 12 REPO-SIDE COMPLETE; NO ROUND IS DONE.** A parallel map stream landed its own pass 12 on `main` in `b71eea92` (`docs/MAP-AUDIT-PASS12.md`, 60 tests) while this side worked. This repo-side record landed beside it under the distinct plan name `docs/MAP-AUDIT-PASS12-REPO.md` with `scripts/test/test_map_pass12_repo_roundN.py`, and no parallel doc, test, source line or ledger row was overwritten. It covers the pass 11 carry list and fresh map faults in `projects/hidden-gems-beta`. Round 1 is skipped (both files are Boofy read-only); rounds 2 to 20 are fixed or verified with tests only: 19 `test_map_pass12_repo_roundN.py` files, 38 new tests. 0 done, 0 real Studio Play frames. Every round waits on its Studio Play proof; no round is marked done without it.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `WalletHud` rows overlap the `GuidanceHud` quest panel at 320 px. | `client/WalletHud.luau`, `client/GuidanceHud.luau` | SKIPPED: both are Boofy read-only files; carried again. |
| 2 | A failed `SeamRush.paid` left the rush seam spent with its prompt disabled and no retry path. | `server/SeamRush.luau`, `server/MiningService.luau` | source check and failed-payout retry simulation; Studio Play rush retry frame. |
| 3 | `DeepWellClient.retryRefresh` stopped after ten seconds. | `client/DeepWellClient.luau` | source check and twelfth-attempt simulation; Studio Play refused pull frame. |
| 4 | `DeepWellClient.retryRefresh` stopped retrying when the reply was not a state table. | `client/DeepWellClient.luau` | source check and nil-reply simulation; Studio Play refused pull frame. |
| 5 | `BibleSweep.rims` had a dead `then "vault" else "vault"` branch for every `Kind` seam. | `server/BibleSweep.luau` | source check and kind-rank simulation; Studio session log. |
| 6 | `GirlCards.addBond` duplicated the push/save block instead of calling `persist`. | `server/GirlCards.luau` | source check and one-save simulation; Studio Play bond frame. |
| 7 | Rush seams lost the `Found a ...` toast after pass 11 round 15. | `server/SeamRush.luau` | source check and toast text simulation; Studio Play rush frame. |
| 8 | `CuttingHouse.cut` left the Glimmer add unprotected after Shards were paid and the core was taken. | `server/CuttingHouse.luau` | source check and refused/throwing Glimmer simulation; Studio Play refused-Glimmer frame. |
| 9 | `ToolOwn.sync` duplicate retirement needed a proof after the carry list. | `server/ToolOwn.luau` | source check and duplicate-retire simulation; Studio Play duplicate tool frame. |
| 10 | `RusticLook.start` locked out a rebuild after its folder was destroyed and after `HG_LookOff`; flicker could stack a second loop. | `server/RusticLook.luau` | source check and destroy/rebuild simulation; Studio session log. |
| 11 | `RusticFinish.start` did not rebuild after `HG_RusticFinish` was destroyed. | `server/RusticFinish.luau` | source check and folder-destroy rebuild simulation; Studio session log. |
| 12 | `CastRigs.start` could lock out a late `TownFolk` and did not rebuild after `HG_CastRigs` was destroyed. | `server/CastRigs.luau` | source check and missing-folk/rebuild simulation; Studio session log. |
| 13 | `RusticForms.start` did not rebuild after its root or one of its three stand folders was destroyed. | `server/RusticForms.luau` | source check and missing-folder rebuild simulation; Studio session log. |
| 14 | `TownFolk.start` runtime rebuild after the live folder was destroyed needed a proof. | `server/TownFolk.luau` | source check and destroy/rebuild simulation; Studio session log. |
| 15 | `MiningService.start` set `started = true` before `Nodes.build` and wiring, locking retries after a throw. | `server/MiningService.luau` | source order check and failed-first-start simulation; Studio session log. |
| 16 | One error inside `MiningService.regrow` killed the regrow loop for every seam. | `server/MiningService.luau` | source check and bad-tick simulation; Studio session log. |
| 17 | `GirlCards.setMode` indexed a nil `Roster` row in its print for an unknown girl id. | `server/GirlCards.luau` | source order check and unknown-girl simulation; Studio Play card mode frame. |
| 18 | `BibleSweep.valueSteps` could step an already stepped part back when a later neighbour matched its new colour. | `server/BibleSweep.luau` | source condition check and three-part simulation; Studio session log. |
| 19 | A paid rush with no live character dropped the heavy core because `giveHeavyCore` returned early. | `server/SeamRush.luau` | source check and missing-character simulation; Studio Play rush frame. |
| 20 | `FallSave` stuck rescue logged the new safe spot name instead of the spot it came from. | `server/FallSave.luau` | source order check and log simulation; Studio Play stuck fall frame. |

## Pass 12 rules

- Status: no round is done; a fixed or verified round stays `TEST ONLY` until its Studio Play proof lands.
- One fault per round; one `scripts/test/test_map_pass12_repo_roundN.py` file per fixed or verified round (round 1 is skipped with no test file, same as pass 11 carry).
- Any round whose fault sits in Boofy's read-only files is skipped and said so; `WalletHud`, `GuidanceHud` and every other read-only file are untouched.
- No game code touched by this side is movement, pickaxe, `RusticShapes.luau`, a parked chibis/mine file, `SAVE-LOCK.md`, `BOARD-BOOFY.md` or Studio work.
- Each round writes its test first, runs it against the unfixed source, then fixes the source and reruns it green.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | SKIPPED read-only: both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy read-only files; 320 px overlap stays open. | no source or test edit; no Studio Play frame. |
| 2 | FIXED test-only: `MiningService.rearm(model)` resets the seam state and calls `setSpent(model, false)`; `SeamRush.paid` calls it on a failed payout before returning false. | `test_map_pass12_repo_round2` 2 pass; no Studio Play frame. |
| 3 | FIXED test-only: `retryRefresh` has no attempt counter; it re-arms `step()` until a table reply lands or a newer token supersedes it. | `test_map_pass12_repo_round3` 2 pass; old `test_map_pass11_carry_round3` updated; no Studio Play frame. |
| 4 | FIXED test-only: `retryRefresh` applies only `type(fresh) == "table"` replies and retries nil or malformed replies. | `test_map_pass12_repo_round4` 2 pass; no Studio Play frame. |
| 5 | FIXED test-only: `BibleSweep.KIND_TIER` maps `tier1`/`seam`/`tier2` to `timber`/`dark`/`vault`; the dead duplicate vault branch is gone. | `test_map_pass12_repo_round5` 2 pass; no Studio Play frame. |
| 6 | FIXED test-only: `Cards.addBond` calls `persist(player)` instead of its duplicate `Save.push`/`Save.save` block. | `test_map_pass12_repo_round6` 2 pass; no Studio Play frame. |
| 7 | FIXED test-only: `SeamRush.paid` toasts `Found a heavy core` after the payout succeeds. | `test_map_pass12_repo_round7` 2 pass; no Studio Play frame. |
| 8 | FIXED test-only: Glimmer add runs in `pcall`; `paidGlimmer` is set only when both `callOk` and `okGlimmer` are true, so a refusal or throw still lands the Shard cut and save. | `test_map_pass12_repo_round8` 2 pass; old `test_map_pass9_round17` updated; no Studio Play frame. |
| 9 | VERIFIED test-only: `ToolOwn.sync` retires duplicate copies of the current tool through `retireExtra`, puts the pickaxe ungrip before rename and reparent, and never destroys the tool. | `test_map_pass12_repo_round9` 2 pass; no Studio Play frame. |
| 10 | FIXED test-only: `Look.start` keeps the live root guard, checks `HG_LookOff` before setting `started`, resets `lights`/`stats` on rebuild; `Look.flickerStart` has one `flickerStarted` guard. | `test_map_pass12_repo_round10` 2 pass; no Studio Play frame. |
| 11 | FIXED test-only: `Finish.start` rebuilds when `folder` is gone or unparented while a second live start still returns early. | `test_map_pass12_repo_round11` 2 pass; no Studio Play frame. |
| 12 | FIXED test-only: `CastRigs.start` checks for `TownFolk` before setting `started` or creating the folder, and checks the live folder on a repeat start. | `test_map_pass12_repo_round12` 2 pass; no Studio Play frame. |
| 13 | FIXED test-only: `Forms.start` requires root and `Trees`/`Rocks`/`Details` live; a missing folder clears the stand folders and rebuilds once. | `test_map_pass12_repo_round13` 2 pass; no Studio Play frame. |
| 14 | VERIFIED test-only: `TownFolk.start` already rebuilds when `builtFolder` is gone; the live-folder guard is recorded before `cacheDoors`. | `test_map_pass12_repo_round14` 2 pass; no Studio Play frame. |
| 15 | FIXED test-only: `MiningService.start` sets `started = true` after `Nodes.build`, prompt wiring and the regrow task start, before the ready print. | `test_map_pass12_repo_round15` 2 pass; no Studio Play frame. |
| 16 | FIXED test-only: the regrow loop calls `pcall(MiningService.regrow)` so one bad seam does not stop later ticks. | `test_map_pass12_repo_round16` 2 pass; old `test_map_pass2_round17` updated; no Studio Play frame. |
| 17 | FIXED test-only: `Cards.setMode` validates `Roster.byId[girlId]` before the met check and prints `g.name`. | `test_map_pass12_repo_round17` 2 pass; no Studio Play frame. |
| 18 | FIXED test-only: `BibleSweep.valueSteps` requires `not seen[a] and not seen[b]` before stepping a part. | `test_map_pass12_repo_round18` 2 pass; no Studio Play frame. |
| 19 | FIXED test-only: `giveHeavyCore` calls `CoreReward(player, tierId)` directly and logs when no root or humanoid exists. | `test_map_pass12_repo_round19` 2 pass; no Studio Play frame. |
| 20 | FIXED test-only: `rescue` captures `previousSpot = rec.spot` before replacing `rec` and logs `previousSpot`; CRLF endings preserved. | `test_map_pass12_repo_round20` 2 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1 (SKIPPED)

- **Roasted:** At 320 px, `WalletHud` rows still overlap the `GuidanceHud` quest panel, so both panels draw over each other.
- **Fixed:** No edit. Both files are Boofy's read-only files and must not be worked around.
- **Verified:** No source or test edit; geometry from pass 9 still applies.
- **New problems:** Carried again: Boofy or the owner must choose which HUD moves or collapses at 320 px.

### Round 2

- **Roasted:** `MiningService._hit` marks a broken rush seam `Spent` and `setSpent` disables its prompt before the deferred `SeamRush.paid` runs. When `DeepWell.addDust` fails, `paid` returns false and the seam stays spent with a disabled prompt and a 99999 s regrow, so the player cannot retry.
- **Fixed:** Added `MiningService.rearm(model)` to clear `respawnAt`, hits, stage, paid flags and cracks, then call `setSpent(model, false)`. `SeamRush.paid` calls it in a `pcall` on the failed-payout branch before returning false.
- **Verified:** `test_map_pass12_repo_round2` 2 pass; existing SeamRush tests `test_map_pass6_round19`, `test_map_pass6_round20`, `test_map_pass7_round2`, `test_map_pass7_round19` and `test_map_pass4_round10` pass (headless specs skip with no luau binary). No Studio Play frame.
- **New problems:** Rearm calls `setSpent(model, false)`, which resets the prompt text to `Mine` rather than `Rush`; the first hit immediately rewrites it to `Mine (n)`. A player still gets no toast that the payout failed and must retry. Carry both for a Play check.

### Round 3

- **Roasted:** `DeepWellClient.retryRefresh` stopped after `attempt < 10`, so a DataStore outage longer than ten seconds left the Deep Well panel on the old balance.
- **Fixed:** Removed the attempt counter and limit; `step()` schedules itself again after a failed refresh until the reply succeeds or a newer `refreshToken` supersedes it.
- **Verified:** `test_map_pass12_repo_round3` 2 pass; old `test_map_pass11_carry_round3` updated for the unbounded contract; `test_map_pass9_round2` updated; no Studio Play frame.
- **New problems:** The 1 s retry has no backoff and continues while its token is current, so a long outage keeps one request a second until a reply lands or another refresh starts. Watch panel-close behaviour in Play.

### Round 4

- **Roasted:** `retryRefresh` treated any successful `InvokeServer` return as fresh state. A nil or malformed reply reached `applyState`, which returns early, and the retry stopped with the old balance still drawn.
- **Fixed:** The success branch now requires `ok and type(fresh) == "table"`; anything else falls through to another `step()`.
- **Verified:** `test_map_pass12_repo_round4` 2 pass; no Studio Play frame.
- **New problems:** A malformed table with bad nested fields can still throw inside `applyState`; a real server should never return one, but a Play refusal should confirm.

### Round 5

- **Roasted:** `BibleSweep.rims` chose `tierName` with `if d:FindFirstAncestor("VillageCavern") then "vault" else "vault"`, so every `Kind` seam without a `SeamTier` painted as vault rank S instead of its own tier.
- **Fixed:** Added `BibleSweep.KIND_TIER = { tier1 = "timber", seam = "dark", tier2 = "vault" }` and used `BibleSweep.KIND_TIER[kind] or "timber"` with rank fallback `"C"`, matching `VillageCavern` and `SeamRush` kind names.
- **Verified:** `test_map_pass12_repo_round5` 2 pass; no Studio Play frame.
- **New problems:** Unknown `Kind` strings now default to timber rank C; confirm in Studio that only `tier1`, `seam` and `tier2` reach this branch.

### Round 6

- **Roasted:** `Cards.addBond` carried its own copy of `Save.push(player)` and `Save.save(player)` after `push(player)` while `meet`, `setParty` and `setMode` used `persist(player)`, so a later save-rule fix could miss bond changes.
- **Fixed:** Replaced the duplicated block with `persist(player)` after the reveal block, keeping push-before-reveal order and saving the revealed flag.
- **Verified:** `test_map_pass12_repo_round6` 2 pass; `test_map_pass11_carry_round11` still passes; no Studio Play frame.
- **New problems:** None new; a Studio bond change should confirm the card reveal and save together.

### Round 7

- **Roasted:** Pass 11 round 15 made `MiningService.reward` return early for a `Rush` seam so only `SeamRush.paid` paid, but that dropped the `Found a ...` toast the normal reward used to show.
- **Fixed:** `SeamRush.paid` now toasts `Found a heavy core` in a `pcall` right after `RushPaid` is set and before `giveHeavyCore`.
- **Verified:** `test_map_pass12_repo_round7` 2 pass; SeamRush regressions pass; no Studio Play frame.
- **New problems:** The toast says `heavy core` rather than naming the rolled tier/grade; confirm wording in a real rush Play.

### Round 8

- **Roasted:** `CuttingHouse.cut` called `Wallet_.add(player, "glimmer", ...)` directly after paying Shards and taking the core. A refused or throwing Glimmer add could abort the cut before the final save and line, or silently claim Glimmer in the line depending on the return.
- **Fixed:** Wrapped the Glimmer add in `pcall`, captured `callOk, okGlimmer`, and set `paidGlimmer` only when both are true. Shards, line, toast, save and attributes still land when Glimmer is refused or throws.
- **Verified:** `test_map_pass12_repo_round8` 2 pass; old `test_map_pass9_round17` source assertion updated and passes; `test_map_pass5_round15` and `test_map_pass5_round2` pass; no Studio Play frame.
- **New problems:** A refused Glimmer is not queued or reported to the player; the line simply omits `+Glimmer`. Play the refused-Glimmer seam to confirm. This also closes the carry note's test gap, not the Studio Play gap.

### Round 9

- **Roasted:** The carry list left `ToolOwn.sync` duplicate retirement waiting on a Play hand check; the code had no source test proving one current copy is kept and duplicates are retired rather than destroyed.
- **Fixed:** No source edit; verified the existing path: `sync` keeps `existing` and calls `retireExtra(player, id, existing)`, the fresh path calls `retireExtra(player, id, fresh)`, and `retireExtra` calls `Pickaxe.ungrip(child, player.Character)` before renaming and reparenting to the retired folder, with no `Destroy`.
- **Verified:** `test_map_pass12_repo_round9` 2 pass; existing map and pickaxe ToolOwn tests pass; no Studio Play frame.
- **New problems:** `retireExtra` resets its local `retired` counter to 1 on each call, so two separate sync calls can both name retired copies `_retired_1` in `HG_ToolRetired`. Names still resolve as retired; carry as a cosmetic cleanup. The Studio Play duplicate-hand check is still owed.

### Round 10

- **Roasted:** `RusticLook.start` set `started = true` before `HG_LookOff` and returned on the flag, so clearing the flag later still skipped the build until a module reload. A destroyed `HG_RusticLook` also blocked rebuild, and `flickerStart` had no loop guard.
- **Fixed:** `Look.start` uses a live-root check before returning on `started`, checks `HG_LookOff` before setting `started`, and resets `lights` and `stats` when it builds. `Look.flickerStart` now has a module-level `flickerStarted` guard so rebuild adds no second Heartbeat loop.
- **Verified:** `test_map_pass12_repo_round10` 2 pass; old `test_map_pass11_carry_round18` still passes; no Studio Play frame.
- **New problems:** The live-root guard returns whenever `HG_RusticLook` exists, even if individual prop subfolders were deleted; a partial prop rebuild still needs a module reload. Carry.

### Round 11

- **Roasted:** `RusticFinish.start` used a plain `if started then return end`, so destroying `HG_RusticFinish` and starting again returned with no folder, domes, sweep or climb.
- **Fixed:** The guard is now `if started then if folder and folder.Parent then return end end`; a missing or unparented folder falls through, resets `added`, destroys any old folder and rebuilds.
- **Verified:** `test_map_pass12_repo_round11` 2 pass; old `test_map_pass11_carry_round16` and `test_map_pass11_round17` pass; no Studio Play frame.
- **New problems:** None new; a Studio session log should confirm one finish pass and one rebuild after deletion.

### Round 12

- **Roasted:** `CastRigs.start` set `started = true` and created `HG_CastRigs` before checking for `TownFolk`. If TownFolk was not built yet, it returned with an empty folder and never built later; destroying the folder also blocked a rebuild.
- **Fixed:** Moved the `TownFolk` lookup before `started = true` and folder creation, and made the guard check `folder and folder.Parent` so a missing folder rebuilds. `made = 0` stays before the old folder lookup.
- **Verified:** `test_map_pass12_repo_round12` 2 pass; old `test_map_pass11_carry_round19` and `test_map_pass11_round19` pass; no Studio Play frame.
- **New problems:** A live `HG_CastRigs` folder is trusted even if its joints were removed from torsos; confirm in Studio. Carry as minor.

### Round 13

- **Roasted:** `RusticForms.start` used a plain `started` guard, so losing `HG_RusticLook` or one of `Trees`, `Rocks` or `Details` left the stand missing and needed a module reload. Rebuilding into live folders would also duplicate parts.
- **Fixed:** The guard now requires the live root and all three folders; when anything is missing it clears the three folders under the root and rebuilds them once.
- **Verified:** `test_map_pass12_repo_round13` 2 pass; old `test_map_pass11_carry_round20` still passes; no Studio Play frame.
- **New problems:** When `HG_RusticLook` is missing, `root` still falls back to `workspace` as before, so rebuilt stand folders sit directly under workspace; start RusticLook first or confirm in Studio. Carry.

### Round 14

- **Roasted:** The carry list said `TownFolk` runtime rebuild now needed a module reload; the code needed a proof that the live-folder guard also allows a rebuild once the folder is destroyed.
- **Fixed:** No source edit; verified `if started and builtFolder and builtFolder.Parent then return builtFolder end`, `builtFolder = holder` before `cacheDoors`, and the fall-through rebuild path.
- **Verified:** `test_map_pass12_repo_round14` 2 pass; old `test_map_pass11_carry_round14` and `test_map_pass11_round6` pass; no Studio Play frame.
- **New problems:** None new; a Studio session log should confirm the third start rebuilds the nine folk once.

### Round 15

- **Roasted:** `MiningService.start` set `started = true` immediately after the guard. A throw in `Nodes.build`, prompt wiring or task setup left the module locked with no seams wired and every later start returning early.
- **Fixed:** Moved `started = true` to after `Nodes.build`, prompt wiring and the regrow `task.spawn`, just before the ready print.
- **Verified:** `test_map_pass12_repo_round15` 2 pass; `test_map_pass6_round2`, `test_map_pass7_round8` and `test_map_pass2_round17` pass; no Studio Play frame.
- **New problems:** A throw after some prompts were wired but before `started = true` lets a retry run the wiring loop again; `HG_MinePrompt` prevents double wiring of the same prompt, so this is acceptable. Carry as minor.

### Round 16

- **Roasted:** The `MiningService.start` regrow loop called `MiningService.regrow()` bare inside `task.spawn`. One error from a bad seam or destroyed model killed the loop for every seam until restart.
- **Fixed:** The loop now calls `pcall(MiningService.regrow)` each second.
- **Verified:** `test_map_pass12_repo_round16` 2 pass; old `test_map_pass2_round17` source phrase updated and passes; no Studio Play frame.
- **New problems:** Errors in regrow are swallowed silently, so a repeated fault would not log; add a counter if Studio shows one. Carry as minor.

### Round 17

- **Roasted:** `Cards.setMode` checked `mode`, then `s.met[girlId]`, wrote the mode, and printed `Roster.byId[girlId].name`. An unknown girl id with a stale `met` entry indexed nil and threw after persistence.
- **Fixed:** Added `local g = Roster.byId[girlId]` and `return false, "No such girl."` before the met check; the print uses `g.name`.
- **Verified:** `test_map_pass12_repo_round17` 2 pass; existing GirlCards carry tests pass; no Studio Play frame.
- **New problems:** None new; a Studio card mode frame should confirm a known girl still switches to card.

### Round 18

- **Roasted:** `BibleSweep.valueSteps` guarded only `not seen[a]`, not `not seen[b]`. If a previously stepped part `b` matched a later unseen neighbour `a` at its new colour, it was stepped a second time and could flip back to its old colour in the same run.
- **Fixed:** The pair condition now requires `not seen[a] and not seen[b]` before stepping `b`.
- **Verified:** `test_map_pass12_repo_round18` 2 pass; no Studio Play frame.
- **New problems:** Pairs are only searched inside each 4-stud grid cell, so a touching pair across a cell boundary is still missed; unchanged from before, note for a later audit. Carry.

### Round 19

- **Roasted:** `giveHeavyCore` returned immediately when `player.Character`, `HumanoidRootPart` or `Humanoid` was missing. If a rush payout landed while the player was between bodies or respawning, `RushPaid` was set and triple Shards paid, but the heavy core vanished.
- **Fixed:** In the missing-character branch, `giveHeavyCore` calls `CoreReward(player, tierId)` to bank the heavy core into the bag and logs that it banked directly.
- **Verified:** `test_map_pass12_repo_round19` 2 pass; SeamRush regression tests pass; no Studio Play frame.
- **New problems:** If the bag is also full at that moment, `CoreReward` refuses and the heavy core is still lost with only the existing `Bag is full` toast. Carry a pending-core retry for a later pass; Play the rush payout during respawn.

### Round 20

- **Roasted:** `FallSave.rescue` replaced `rec` with the safe named ground before printing `tostring(rec.spot)`, so the stuck-rescue log always said `named ground (checked)` instead of naming where the player was stuck.
- **Fixed:** Captured `local previousSpot = rec.spot` before the `nearestSafeGround` lookup and printed `tostring(previousSpot)`.
- **Verified:** `test_map_pass12_repo_round20` 2 pass; CRLF line endings preserved; no Studio Play frame.
- **New problems:** None new; a Studio stuck fall should log the real prior spot name.

## Close-out (plan side)

- 20 rounds attempted: round 1 skipped (Boofy read-only `WalletHud`/`GuidanceHud` 320 px overlap); rounds 2 to 20 fixed or verified with tests only: 19 `scripts/test/test_map_pass12_repo_roundN.py` files, 38 new tests.
- 0 rounds done; 0 real Studio Play frames. Every fixed or verified round stays `TEST ONLY` until the Play proof named in its row lands.
- Parallel map pass 12 (`b71eea92`, `docs/MAP-AUDIT-PASS12.md`, 60 tests) stays untouched on main; this side keeps its own plan under `docs/MAP-AUDIT-PASS12-REPO.md`, `scripts/test/test_map_pass12_repo_roundN.py` and `map pass 12 repo` ledger rows.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement, pickaxe or `RusticShapes.luau` files were edited; no Studio work, save or publish.
- Old source-phrase assertions updated for changed source only: `test_map_pass11_carry_round3.py`, `test_map_pass2_round17.py`, `test_map_pass9_round2.py`, `test_map_pass9_round17.py`.
- Full suite after all changes: 2769 tests, 300 skipped (no luau binary in this workspace); only the known pre-existing failure `BOARD-BOOFY.md` silence (`test_standing_rules.test_the_boards_are_not_silent`). The count mirror is synced by `maintain.py --write --tests 2769`. Upstream `1967d5dd` aligned stale map specs (including `test_map_pass8_round10`) for Round 12/13 and pickaxe fixes.
- New problems carried to pass 13: `WalletHud`/`GuidanceHud` 320 px overlap (Boofy read-only); `SeamRush` failed-payout rearm resets prompt text to `Mine` and gives no failure toast; `DeepWellClient` unbounded retry has no backoff and runs until a reply or new token; `ToolOwn.retireExtra` repeats `_retired_1` names across calls and still needs a Play duplicate-hand check; `RusticLook` only rebuilds when the root is gone, not partial missing props; `RusticForms` rebuild falls back to `workspace` when `HG_RusticLook` is missing; `CastRigs` trusts a live folder even if joints were removed; `BibleSweep.valueSteps` misses touching pairs across 4-stud cell borders and `BibleSweep.start` still locks out a full rerun; `SeamRush` direct-bank fallback loses the heavy core if the bag is full; `CuttingHouse.cut` refused Glimmer is not reported or queued; `MiningService.regrow` errors are swallowed silently; `MiningService.start` retry after partial wiring relies on `HG_MinePrompt`; `DeepWellClient` malformed nested state can still throw in `applyState`.
