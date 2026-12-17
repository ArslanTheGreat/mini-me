# MAP-AUDIT-20 pass 11 carry-list follow-up plan (2026-12-17)

**Status: PASS 11 CARRY-LIST FOLLOW-UP ON PLAN SIDE COMPLETE; NO ROUND IS DONE.** A parallel map stream already landed the main pass 11 plan in `docs/MAP-AUDIT-PASS11.md`; this follow-up covers the pass 10 carry list and fresh rounds 2 to 20 with 39 tests in 19 `test_map_pass11_carry_roundN.py` files, round 1 skipped because both files are Boofy read-only files. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it. Real Studio Play on the owner's laptop is blocked while another process holds the SAVE-LOCK for map rounds.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `WalletHud` rows overlap the `GuidanceHud` quest panel at 320 px. | `client/WalletHud.luau`, `client/GuidanceHud.luau` | SKIPPED: both are Boofy read-only files; carried from pass 10 round 1. |
| 2 | `Save.flush` and the retry worker call `markConflict(key)` after `Save.leave` removed the session, so no player gets `HG_SaveState = "conflict"`. | `server/Save.luau` | source check and leave-then-conflict simulation; Studio Play save conflict frame. |
| 3 | `DeepWellClient.retryRefresh` gives up after three tries, so a short DataStore outage leaves the panel on the old balance. | `client/DeepWellClient.luau` | source check and sixth-attempt simulation; Studio Play refused pull frame. |
| 4 | `Hoverboard.equip` leaves the board welded to a rider who dies while mounted until respawn. | `server/Hoverboard.luau` | source check and death-while-mounted simulation; Studio Play ride death frame. |
| 5 | `Claim.claim` clears only sign line 4 and leaves the old owner's collect prompt enabled and HUD chip stale. | `server/Claim.luau` | source order and claim-reset simulation; Studio Play reclaim frame. |
| 6 | `Clutter.start` has no started guard and never resets its `added` counter. | `server/Clutter.luau` | source guard and two-start simulation; Studio session log. |
| 7 | `CreatureSkin.start` has no started guard, so a second call adds another DescendantAdded watcher and Heartbeat loop. | `server/CreatureSkin.luau` | source guard and two-start simulation; Studio session log. |
| 8 | `AreaLight.start` has no started guard and never resets its `lights` counter. | `server/AreaLight.luau` | source guard and two-start simulation; Studio session log. |
| 9 | `FallSave` stuck rescue leaves `st.n` counting when no safe named ground exists, because the reset sits inside `if safe then`. | `server/FallSave.luau` | source order and no-safe-ground simulation; Studio Play stuck fall frame. |
| 10 | `RushHud.guideOpen` reads `guide.Enabled` without an `IsA("ScreenGui")` check. | `client/RushHud.luau` | source order and guide-type simulation; Studio Play carry plus guide frame. |
| 11 | `GirlCards.meet`, `setParty` and `setMode` push state but never call `Save.save`, so party and mode changes are lost on leave. | `server/GirlCards.luau` | source checks and persist simulation; Studio Play party change and rejoin. |
| 12 | `CuttingHouse.gradeNameFor` falls through to grade I for an unknown or invalid non-empty `gradeName` instead of using numeric `core.grade`. | `server/CuttingHouse.luau` | source check and grade fallback simulation; Studio Play cut frame. |
| 13 | `FallSave.forget` and the respawn clear block do not clear `prevPos[player]`, so stale teleport memory survives. | `server/FallSave.luau` | source check and forget simulation; Studio Play respawn frame. |
| 14 | `TownFolk.start` has no started guard, so a second call destroys and rebuilds the town. | `server/TownFolk.luau` | source guard and two-start simulation; Studio session log. |
| 15 | A rush seam prompt pays a normal core through `MiningService.reward` and then the heavy core through `SeamRush.paid`, giving two cores. | `server/MiningService.luau` | source order and reward simulation; Studio Play rush seam frame. |
| 16 | `RusticFinish.start` has no started guard and never resets its `added` counter; a second call rebuilds the climb. | `server/RusticFinish.luau` | source guard and two-start simulation; Studio session log. |
| 17 | `BibleSweep.start` has no started guard, so a second call runs value steps again and flips paired colours back. | `server/BibleSweep.luau` | source guard and two-start simulation; Studio session log. |
| 18 | `RusticLook.start` has no started guard, so a second call re-adds lights and connects another flicker Heartbeat loop. | `server/RusticLook.luau` | source guard and two-start simulation; Studio session log. |
| 19 | `CastRigs.start` has no started guard, so a second call adds duplicate `WorkShoulder` joints on the folk torsos. | `server/CastRigs.luau` | source guard and two-start simulation; Studio session log. |
| 20 | `RusticForms.start` has no started guard and never resets `added`, so a second call duplicates the tree, rock and detail stand. | `server/RusticForms.luau` | source guard and two-start simulation; Studio session log. |

## Pass 11 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files, movement, pickaxe or `RusticShapes.luau`.
- No parked chibis, mine, `SAVE-LOCK.md`, `BOARD-BOOFY.md` or Studio work was edited.
- Each round writes its tests first, runs them against the unfixed source, then fixes the source and reruns them green.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | SKIPPED read-only: both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy read-only files; layout overlap at 320 px stays open. | no source or test edit; no Studio Play frame. |
| 2 | FIXED test-only: pending keeps its player and `markConflict(key, who)` sets the conflict attribute even without a session; worker and flush pass `entry.player`. | `test_map_pass11_carry_round2` 2 pass; `test_map_pass9_round1` updated and passes; no Studio Play frame. |
| 3 | FIXED test-only: refresh retry limit raised from three tries to ten. | `test_map_pass11_carry_round3` 2 pass; `test_map_pass9_round2` updated and passes; no Studio Play frame. |
| 4 | FIXED test-only: `equip` stores the character and connects `hum.Died` to drop the board; `dropBoard` disconnects the hook. | `test_map_pass11_carry_round4` 2 pass; `test_map_pass9_round8` passes; no Studio Play frame. |
| 5 | FIXED test-only: forward-declared `setPendingText`; `Claim.claim` calls it after `plot.pending = 0`, clearing sign line 4, collect prompt and chip. | `test_map_pass11_carry_round5` 2 pass; old claim tests updated and pass; no Studio Play frame. |
| 6 | FIXED test-only: started guard at the top of `Clutter.start` and `added = 0` after the guard. | `test_map_pass11_carry_round6` 2 pass; no Studio Play frame. |
| 7 | FIXED test-only: started guard before `scan()` in `CreatureSkin.start`. | `test_map_pass11_carry_round7` 2 pass; no Studio Play frame. |
| 8 | FIXED test-only: started guard and `lights = 0` at the top of `AreaLight.start`. | `test_map_pass11_carry_round8` 2 pass; no Studio Play frame. |
| 9 | FIXED test-only: `st.n = 0` moved after the `if safe then` block in the stuck branch. | `test_map_pass11_carry_round9` 2 pass; no Studio Play frame. |
| 10 | FIXED test-only: `guideOpen` refuses a non-ScreenGui before reading `Enabled`. | `test_map_pass11_carry_round10` 2 pass; `test_map_pass10_round18` updated and passes; no Studio Play frame. |
| 11 | FIXED test-only: shared `persist` helper pushes and saves; `meet`, `setParty` and `setMode` call it after `push`. | `test_map_pass11_carry_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: unknown or invalid name falls back to the clamped numeric grade in `gradeNameFor`. | `test_map_pass11_carry_round12` 2 pass; `test_map_pass8_round13` passes; no Studio Play frame. |
| 13 | FIXED test-only: `prevPos[player] = nil` added to `FallSave.forget` and the respawn clear block; CRLF preserved. | `test_map_pass11_carry_round13` 2 pass; no Studio Play frame. |
| 14 | VERIFIED test-only: `TownFolk.start` live-folder `builtFolder` guard from the parallel pass 11 returns before folder teardown; carry test aligned to it. | `test_map_pass11_carry_round14` 2 pass; `test_map_pass10_round20` passes; no Studio Play frame. |
| 15 | FIXED test-only: `MiningService.reward` returns early for a `Rush` seam so only `SeamRush.paid` pays the heavy core. | `test_map_pass11_carry_round15` 2 pass; no Studio Play frame. |
| 16 | FIXED test-only: started guard and `added = 0` at the top of `Finish.start`. | `test_map_pass11_carry_round16` 2 pass; no Studio Play frame. |
| 17 | FIXED test-only: started guard after the HollowRings check in `BibleSweep.start`. | `test_map_pass11_carry_round17` 2 pass; no Studio Play frame. |
| 18 | FIXED test-only: started guard before atmosphere, paint and flicker setup in `Look.start`. | `test_map_pass11_carry_round18` 2 pass; no Studio Play frame. |
| 19 | FIXED test-only: started guard before tool rebuild in `CastRigs.start`. | `test_map_pass11_carry_round19` 2 pass; no Studio Play frame. |
| 20 | FIXED test-only: started guard and `added = 0` at the top of `Forms.start`. | `test_map_pass11_carry_round20` 2 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1 (SKIPPED)

- **Roasted:** At 320 px, `WalletHud` rows overlap the `GuidanceHud` quest panel, so both panels write over each other.
- **Fixed:** No edit. Both files are Boofy's read-only files and this pass must not touch them.
- **Verified:** Geometry from pass 9 still applies; no test file and no source edit were made for this round.
- **New problems:** Carried again: Boofy or the owner must choose which HUD moves or collapses at 320 px.

### Round 2

- **Roasted:** `markConflict(key)` only looped `sessions`. When `Save.flush` or the retry worker found a conflict after `Save.leave` removed the session, nothing set `HG_SaveState = "conflict"` on the player, so the client never learned the write was refused.
- **Fixed:** `remember` keeps `player = player` in the pending entry; `markConflict(key, who)` sets the conflict attribute on `who` when present; both call sites pass `entry.player`.
- **Verified:** `test_map_pass11_carry_round2` 2 pass; `test_map_pass9_round1` updated for the new signature and call and passes (headless skip without luau).
- **New problems:** None new; a Studio conflict after leave should show the conflict state on the next join.

### Round 3

- **Roasted:** `DeepWellClient.retryRefresh` retried only while `attempt < 3`, so a 4 s DataStore outage ended the refresh loop and left the panel on the old balance.
- **Fixed:** Raised the bounded retry limit to ten tries at 1 s apart and updated the comment.
- **Verified:** `test_map_pass11_carry_round3` 2 pass; `test_map_pass9_round2` updated and passes (headless skip without luau).
- **New problems:** An outage longer than ten seconds still ends the retry; a later manual refresh is the fallback. Carry a longer backoff check if Play shows it.

### Round 4

- **Roasted:** `Board.equip` checked health before mounting, but once mounted nothing listened for `hum.Died`. A rider who died kept the board welded to the corpse until respawn.
- **Fixed:** `equip` stores `character = c` and connects `hum.Died` to call `dropBoard` when the current riding character dies; `dropBoard` disconnects and clears `diedConn` before destroying the weld and model.
- **Verified:** `test_map_pass11_carry_round4` 2 pass; `test_map_pass9_round8` still passes with one dead guard and no second return.
- **New problems:** None new; a Studio ride death should show the board gone at once.

### Round 5

- **Roasted:** `Claim.claim` manually cleared sign line 4, but the old owner's `collectPrompt` stayed enabled and the new owner's `Claim_Pending` chip was not reset through the shared helper. `setPendingText` was defined after `Claim.claim`, so it could not be called there.
- **Fixed:** Added forward declaration `local setPendingText` before the claiming section, changed the definition to `setPendingText = function(plot)`, and replaced the manual line clear in `Claim.claim` with `setPendingText(plot)`.
- **Verified:** `test_map_pass11_carry_round5` 2 pass; `test_map_pass9_round14`, `test_map_pass7_round11` and `test_map_pass8_round15` updated for the new phrase and pass.
- **New problems:** `setPendingText` disables `collectPrompt` now during claim; a Studio reclaim should confirm the old collect prompt closes.

### Round 6

- **Roasted:** `Clutter.start` rebuilt `HG_Clutter` on every call with no started guard, and `added` accumulated across calls so its summary counted old runs too.
- **Fixed:** Added `local started = false` with an early return and `started = true`, and reset `added = 0` before the folder rebuild.
- **Verified:** `test_map_pass11_carry_round6` 2 pass: guard before reset and reset before folder lookup; two-start simulation builds once.
- **New problems:** None new; a Studio session log should confirm one clutter build.

### Round 7

- **Roasted:** `CreatureSkin.start` had no guard. A second call added another `DescendantAdded` watcher and another Heartbeat loop while scanning and dressing all creatures again.
- **Fixed:** Added `local started = false` with an early return and `started = true` before `scan()`.
- **Verified:** `test_map_pass11_carry_round7` 2 pass: guard before `scan()` and two-start simulation keeps one heartbeat.
- **New problems:** None new; a Studio session log should confirm one crest loop.

### Round 8

- **Roasted:** `AreaLight.start` had no guard. A second call rebuilt `HG_AreaLight` and added to the module `lights` counter without reset, so totals doubled across runs.
- **Fixed:** Added `local started = false` with an early return and `started = true`, then `lights = 0` before the folder rebuild.
- **Verified:** `test_map_pass11_carry_round8` 2 pass: guard before reset before folder lookup; two-start simulation keeps one total.
- **New problems:** None new; `test_day_cycle` still passes.

### Round 9

- **Roasted:** Pass 10 moved the stuck rescue to `nearestSafeGround` but left `st.n = 0` inside `if safe then`. With no safe named ground, `st.n` kept growing forever and the rescue log said stuck on every fall.
- **Fixed:** Removed `st.n = 0` from the `if safe then` branch and set it after the branch inside the stuck block.
- **Verified:** `test_map_pass11_carry_round9` 2 pass: source order has the stuck print before the reset; simulation clears the counter with and without a safe spot.
- **New problems:** With no safe spot the rescue still uses the earlier checked record; a Studio stuck fall should confirm the counter clears.

### Round 10

- **Roasted:** Pass 10 added `guide.Enabled ~= true` before checking `FieldGuide`, but `guide` could be a non-ScreenGui named GuideHud, which errors on the Enabled read.
- **Fixed:** Changed the check to `if not guide:IsA("ScreenGui") or guide.Enabled ~= true then return false end`.
- **Verified:** `test_map_pass11_carry_round10` 2 pass: `IsA` check is first; simulation refuses a Folder and a disabled ScreenGui, accepts enabled. `test_map_pass10_round18` updated and passes.
- **New problems:** None new; a Studio carry frame should confirm the line hides only for a real enabled guide.

### Round 11

- **Roasted:** `GirlCards.addBond` pushed and saved, but `meet`, `setParty` and `setMode` only pushed attributes. Party and mode changes never reached `Save.save`, so a rejoin restored the old party or mode.
- **Fixed:** Added shared `persist(player)` helper that pushes and saves; called it after `push(player)` in `meet`, `setParty` and `setMode`.
- **Verified:** `test_map_pass11_carry_round11` 3 pass: helper source, call order in all three functions, persist simulation.
- **New problems:** `addBond` keeps its own copy of the same push/save block; a later cleanup can fold it into `persist`. Carry as minor.

### Round 12

- **Roasted:** `CuttingHouse.gradeNameFor` mapped only an empty or non-string name from numeric `core.grade`. An unknown string such as `"VII"` or `"bogus"` matched no letter, left `at = 1`, and paid grade I instead of the numeric grade.
- **Fixed:** Made `at` start as `nil`, and when no letter matches, derive it from clamped numeric `core.grade` before adding the bonus.
- **Verified:** `test_map_pass11_carry_round12` 2 pass: source fallback and simulation with unknown name grade 4, bonus lift, known name and no numeric grade. `test_map_pass8_round13` still passes.
- **New problems:** None new; a Studio cut of a malformed save core should pay its numeric grade.

### Round 13

- **Roasted:** `FallSave.forget` cleared last, cool, saves and stuck, and `PlayerRemoving` cleared `prevPos`, but `forget` and the respawn clear block did not clear `prevPos`. A stale position could make the next frame look like a teleport.
- **Fixed:** Added `prevPos[player] = nil` in `forget` and after `stuck[player] = nil` in the `CharacterAdded` block; CRLF line endings preserved.
- **Verified:** `test_map_pass11_carry_round13` 2 pass: source contains the clear in both blocks; simulation removes the stale entry.
- **New problems:** None new; a Studio respawn should confirm the next step is not read as a teleport.

### Round 14

- **Roasted:** `TownFolk.start` destroyed and rebuilt the `TownFolk` folder on every call, recreating models and leaving any existing dresser or cast rigs pointing at old models.
- **Fixed:** The parallel pass 11 already added `local started = false` and a live `builtFolder` guard that returns before folder teardown on a second start; this round is verified against that stronger guard, and the carry test now checks it.
- **Verified:** `test_map_pass11_carry_round14` 2 pass: guard before teardown; two-start simulation builds once. `test_map_pass10_round20` passes.
- **New problems:** The guard also blocks an intentional runtime rebuild; a module reload is now required for that. Carry as a note.

### Round 15

- **Roasted:** The rush prompt called `MiningService._hit(player, model)` in normal mode. `onPrompt` reached `reward` and added a normal core for the seam, then the deferred `SeamRush.paid` gave the heavy rush core too, so one rush paid two cores.
- **Fixed:** `MiningService.reward` now returns early when the model has the `Rush` attribute, leaving the rush payout to `SeamRush.paid` alone.
- **Verified:** `test_map_pass11_carry_round15` 2 pass: reward skip sits after the quiet guard and before `Mining.makeCore`; simulation counts one normal core and no extra rush core.
- **New problems:** Rush seams no longer toast "Found a ..." from `reward`; a Studio rush should confirm the heavy core prompt and message still show. Carry a message check.

### Round 16

- **Roasted:** `RusticFinish.start` had no guard and `added` accumulated. A second call rebuilt domes, sweep and climb, adding duplicate climb braces and roofs into the new folder while the old count stayed high.
- **Fixed:** Added `local started = false` with an early return and `started = true`, then `added = 0` before folder teardown.
- **Verified:** `test_map_pass11_carry_round16` 2 pass: guard before reset before folder lookup; two-start simulation builds once.
- **New problems:** None new; a Studio session log should confirm one finish pass.

### Round 17

- **Roasted:** `BibleSweep.start` had no guard. `valueSteps` swaps paired colours within a family, so a second run flipped the pairs back while reporting stepped counts again.
- **Fixed:** Added `local started = false`; after the HollowRings early return, `start` returns when started and sets `started = true`.
- **Verified:** `test_map_pass11_carry_round17` 2 pass: guard sits after the HollowRings check and before `audit(false)`; two-start simulation audits once.
- **New problems:** HollowRings still skips without setting started; an intentional re-run needs a module reload. Carry as minor.

### Round 18

- **Roasted:** `RusticLook.start` had no guard. A second call appended more lights to the `lights` table and connected another flicker Heartbeat loop while repainting and rebuilding props.
- **Fixed:** Added `local started = false` with an early return and `started = true` before `Look.LocalAtmosphere` and all build stages.
- **Verified:** `test_map_pass11_carry_round18` 2 pass: guard before atmosphere and repaint; one `Look.flickerStart()` call; two-start simulation keeps one loop.
- **New problems:** None new; a Studio session log should confirm one flicker loop.

### Round 19

- **Roasted:** `CastRigs.start` had no guard. The old tool folder was destroyed, but `WorkShoulder` Motor6D joints parented to each torso survived; a second call added another joint per role on the same torso.
- **Fixed:** Added `local started = false` with an early return and `started = true` before the old folder teardown.
- **Verified:** `test_map_pass11_carry_round19` 2 pass: guard before folder lookup; two-start simulation keeps one joint set.
- **New problems:** None new; a Studio session log should confirm one shoulder joint per tool holder.

### Round 20

- **Roasted:** `RusticForms.start` had no guard and never reset `added`. The tree, rock and detail builders add into reusable folder names under `HG_RusticLook`, so a second call duplicated the stand and reported a combined count.
- **Fixed:** Added `local started = false` with an early return and `started = true`, then `added = 0` before root lookup and builders.
- **Verified:** `test_map_pass11_carry_round20` 2 pass: guard before reset before `Forms.trees()`; two-start simulation builds once.
- **New problems:** None new; a Studio session log should confirm one forms pass.

## Close-out (plan side)

- 20 rounds attempted: rounds 2 to 20 fixed with tests only (19 rounds, 39 pass 11 tests), round 1 skipped because both files are Boofy read-only.
- 0 rounds done; 0 real Studio Play frames. Every fixed round stays `TEST ONLY` until the Play proof named in its row lands.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement, pickaxe or `RusticShapes.luau` files were edited; no Studio work.
- Old test assertions updated for changed source phrases only: `scripts/test/test_map_pass7_round11.py`, `test_map_pass8_round15.py`, `test_map_pass9_round1.py`, `test_map_pass9_round2.py`, `test_map_pass9_round14.py`, `test_map_pass10_round18.py`.
- Full suite after rebase, merge with parallel pass 11 and count sync: 2558 tests, 283 skipped (no luau binary in this workspace); 2 pre-existing failures outside this pass: `test_pickaxe_pass335` counts the parallel BUCK handoff heading as a second pickaxe 335 topic, and `BOARD-BOOFY.md` silence (`test_the_boards_are_not_silent`). The count mirror is synced by `maintain.py --write --tests 2538`.
- No source files outside `projects/hidden-gems-beta/src` were edited; 16 beta source files carry this follow-up (AreaLight and CastRigs merge both the parallel guard/counter fixes and the carry guard; CreatureSkin and TownFolk already carry the parallel live-folder/crest guard), plus tests, `docs/MAP-AUDIT-PASS11-CARRY.md`, `docs/PROOF-LEDGER.md`, `BOARD-BUFFY.md`, `README.md`, `projects/hidden-gems/progress.json` and `plans/QUEUE-REPO.md`. The parallel pass 11 `docs/MAP-AUDIT-PASS11.md` and `test_map_pass11_roundN.py` files are untouched.
- New problems carried to pass 12: `WalletHud`/`GuidanceHud` 320 px overlap (Boofy read-only); failed `SeamRush.paid` leaves the rush prompt disabled by `setSpent` with no retry path; `DeepWellClient` retry still stops after ten seconds; `BibleSweep.rims` has a dead conditional `local tierName = if d:FindAncestor("VillageCavern") then "vault" else "vault"` (kind-tier mapping undecided); `GirlCards.addBond` still duplicates the push/save block instead of using `persist`; `CuttingHouse.cut` refused-Glimmer Play seam check; `ToolOwn.sync` duplicate retirement Play hand check; rush seam payout lost its "Found a ..." toast; runtime rebuild of `TownFolk`, `BibleSweep`, `RusticLook`, `RusticFinish`, `CastRigs` and `RusticForms` now needs a module reload.
