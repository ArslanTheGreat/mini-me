# MAP-AUDIT-20 pass 19 redo on the v794 baseline (2026-12-17, TEST ONLY)

Pass 19 is the next map audit after `docs/MAP-AUDIT-PASS18.md`. The earlier pass 19 commit `5bf47f1f` was superseded by the complete v794 restore (`cdca180f`), which rolled BETA back to v794 scripts and left those old tests skipped. This pass 19 redoes all 20 rounds fresh on current `main` (v794 baseline plus later lane merges): 20 new fault fixes with 38 focused tests (one headless Luau test skipped on this VM because there is no `luau` binary).

Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done. The map was judged as a player walks it: spawn and mine-mouth sign, quest board and quest notice, left tracker, HUD at 320 px (health, shards, tracker, buttons, notices, no overlap), doors, plaza rim and floor edges. Lighting stays dim and hazy: no lighting pass was run, no blown-out whites were added, and lighting files were not touched. No Boofy read-only file, 5 protected R6 file, movement/pickaxe source, `SAVE-LOCK.md`, save or publish was touched.

## Rounds

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/TravelDoors.luau`: async `TeleportInitFailed` retries restarted at 2 and never reached the five-attempt cap, so a door could retry forever. | Track tries per player, count from stored tries, finish at `Cfg.attempts`, clear tries in `finish` and `PlayerRemoving`; map copy synced. | `test_map_pass19_round1` 3 tests OK; proof `captures/map-audit-pass19/round-01/proof.md`. Studio Play owed. |
| 2 | `server/DeepWell.luau`: load accepted NaN, infinite, negative and fractional saved dust, pity, pulls and refundOwed. | Added `safeWhole(value, cap)` and sanitize each saved number after the pinned `tonumber` lines; map copy synced. | `test_map_pass19_round2` 2 tests OK; proof `captures/map-audit-pass19/round-02/proof.md`. |
| 3 | `server/DeepWell.luau`: load copied arbitrary collection keys and bad counts into live profiles. | Build `cleanCollection` from `DeepWell.GIRLS` with `safeWhole` counts (positive, cap 1000000); map copy synced. | `test_map_pass19_round3` 2 tests OK; proof `captures/map-audit-pass19/round-03/proof.md`. |
| 4 | `server/DeepWell.luau`: `addDust` let negative and zero amounts reach `math.max(1, ...)` and created one Shard. | Refuse non-finite and `amount <= 0` after the finite guard and return the current balance; map copy synced. | `test_map_pass19_round4` 2 tests OK (headless skipped on this VM, no `luau`); proof `captures/map-audit-pass19/round-04/proof.md`. |
| 5 | `client/DeepWellClient.luau`: `applyState` used raw dust, pity and collection values for the Shards chip labels and stored raw state. | Added `safeWhole`; sanitize cost, pity, pulls, dust and collection; labels and stored state use clean whole numbers on both copies. | `test_map_pass19_round5` 1 test OK; proof `captures/map-audit-pass19/round-05/proof.md`. |
| 6 | `client/DeepWellClient.luau`: refusal refresh treated a successful pcall returning nil or a non-table as valid state. | Both pull refusal branches require `okState and type(fresh) == "table"` before `applyState`, else `retryRefresh`; map copy matches. | `test_map_pass19_round6` 1 test OK; proof `captures/map-audit-pass19/round-06/proof.md`. |
| 7 | `server/SeamFloor.luau`: trusted a NaN or infinite `FloorY` attribute and placed the floor slab at NaN at the mine seam edge. | Clear a non-finite attribute before `floorTop`; `floorTop` uses the attribute only when a number, then existing ground or the seam position; map place guard kept. | `test_map_pass19_round7` 2 tests OK; proof `captures/map-audit-pass19/round-07/proof.md`. |
| 8 | `server/SeamRush.luau`: `giveHeavyCore` accepted infinite `WalkSpeed` and set an infinite heavy-core slow. | Check base finite and positive with fallback 18 before `applied = base * SLOW`; map copy synced. | `test_map_pass19_round8` 2 tests OK; proof `captures/map-audit-pass19/round-08/proof.md`. |
| 9 | `server/CuttingHouse.luau`: `rateFor` errored on a non-table core or non-number/infinite tier. | Return nil for a non-table core; parse `rawTier` with finite fallback 1 before the clamp; map copy synced. | `test_map_pass19_round9` 2 tests OK; proof `captures/map-audit-pass19/round-09/proof.md`. |
| 10 | `client/GirlCompanions.luau`: `findWait` looped forever when `GirlCardRemotes` were missing, holding the companion card thread. | Bound `findWait` tries (60 / 20), return early with a print when remotes or children are missing; keep `cardsOn = false` and B toggle; map copy matches. | `test_map_pass19_round10` 3 tests OK; proof `captures/map-audit-pass19/round-10/proof.md`. |
| 11 | `client/GirlCompanions.luau`: `refresh` could throw on `InvokeServer` and `Changed` accepted non-table state or bad party entries. | `pcall` refresh, require table state, guard girls and party tables, share `redraw`; `partyKey` keeps string ids only; map copy matches. | `test_map_pass19_round11` 3 tests OK; proof `captures/map-audit-pass19/round-11/proof.md`. |
| 12 | `server/GirlCards.luau`: `saved` trusted non-table profile fields, corrupt bonds and invalid party entries. | Normalize nested tables, finite clamped bond, `card` mode, boolean revealed, and a clean met-only party with starter fallback; map copy matches. | `test_map_pass19_round12` 1 test OK; proof `captures/map-audit-pass19/round-12/proof.md`. |
| 13 | `server/GirlCards.luau`: `setParty` errored on a non-table list and non-string ids. | Require a table list, accept only string met Roster ids, push then persist; map copy matches. | `test_map_pass19_round13` 1 test OK; proof `captures/map-audit-pass19/round-13/proof.md`. |
| 14 | `server/PhysicalMining.luau`: accepted an infinite `Hits` attribute so a seam never broke. | Floor `needed` before the finite check and fall back to 4 at infinity; map copy synced. | `test_map_pass19_round14` 2 tests OK; proof `captures/map-audit-pass19/round-14/proof.md`. |
| 15 | `server/PhysicalMining.luau`: accepted an infinite `MineStr` attribute and broke the seam on the next hit. | Floor `hits` before the finite check and reset to 0 at infinity; map copy synced. | `test_map_pass19_round15` 2 tests OK; proof `captures/map-audit-pass19/round-15/proof.md`. |
| 16 | `server/Claim.luau`: `restorePlots` trusted malformed saved owner, name and lastSeen values. | Require a positive integer owner, string name fallback `Miner`, and a finite clamped last time; map copy synced. | `test_map_pass19_round16` 1 test OK; proof `captures/map-audit-pass19/round-16/proof.md`. |
| 17 | `server/FallSave.luau`: treated an infinite or future `HG_DeepGateAt` as a fresh gate and forgot ground every frame. | `byGate` now requires a finite past timestamp within 2 s (`gateAt <= now`); map copy synced. | `test_map_pass19_round17` 2 tests OK; proof `captures/map-audit-pass19/round-17/proof.md`. |
| 18 | `server/Guidance.luau`: `QuestPrompt` used default priority and tied `NpcTalk`'s Talk prompt on quest givers at the quest board. | Set `QuestPrompt.Priority = 10` before parenting (create and reused branches); map copy synced with layout guards kept. | `test_map_pass19_round18` 2 tests OK; proof `captures/map-audit-pass19/round-18/proof.md`. |
| 19 | `server/People.luau`: `walkLoop` trusted malformed waypoints and speed and wrote a NaN CFrame after repeated vertical stalls. | Require two valid waypoints, finite positive speed fallback 5, and guarded `flatUnit` in heartbeat nudges; map copy synced. | `test_map_pass19_round19` 2 tests OK; proof `captures/map-audit-pass19/round-19/proof.md`. |
| 20 | `server/Save.luau`: retry success could delete a newer pending snapshot captured while `UpdateAsync` yielded, and it left the player's `HG_SaveState` at `retry` after the save actually wrote. | Added `retryPending`: update a newer pending expected revision, update the live session expected and profile revision, clear `HG_SaveState` only when nothing else is pending; worker clears pending only on identity match; map copy synced. | `test_map_pass19_round20` 2 tests OK; proof `captures/map-audit-pass19/round-20/proof.md`. |

## Round log

- **Round 1 (TravelDoors retry cap):** Owner `server/TravelDoors.luau` and map `Server/TravelDoors.luau`. Async retry count restarts roasted. Fixed per-player tries, cap check and cleanup. `test_map_pass19_round1` failed first then 3 OK; Play owed.
- **Round 2 (DeepWell saved numbers):** Owner `server/DeepWell.luau` and map `Server/DeepWell.luau`. Saved dust/pity/pulls/refundOwed sanitized with `safeWhole`. Failed first then 2 OK; Play owed.
- **Round 3 (DeepWell collection):** Owner `server/DeepWell.luau` and map copy. Clean collection from known GIRLS with positive whole counts. Failed first then 2 OK; Play owed.
- **Round 4 (DeepWell addDust):** Owner `server/DeepWell.luau` and map copy. Non-positive and non-finite amounts refused. Failed first then 2 OK (headless skipped); Play owed.
- **Round 5 (DeepWell HUD state):** Owner `client/DeepWellClient.luau` and map `Client/DeepWellClient.luau`. Clean Shards chip, pity and collection values. Failed first then 1 OK; Play owed.
- **Round 6 (DeepWell refusal refresh):** Owner `client/DeepWellClient.luau` and map copy. Refusal refresh requires a table reply. Failed first then 1 OK; Play owed.
- **Round 7 (SeamFloor attribute):** Owner `server/SeamFloor.luau` and map `Server/SeamFloor.luau`. Non-finite FloorY cleared; map place guard kept. Failed first then 2 OK; Play owed.
- **Round 8 (SeamRush base speed):** Owner `server/SeamRush.luau` and map `Server/SeamRush.luau`. Base speed finite positive fallback 18. Failed first then 2 OK; Play owed.
- **Round 9 (CuttingHouse rateFor):** Owner `server/CuttingHouse.luau` and map `Server/CuttingHouse.luau`. Non-table core refused; raw tier finite fallback 1. Failed first then 2 OK; Play owed.
- **Round 10 (GirlCompanions findWait):** Owner `client/GirlCompanions.luau` and map `Client/GirlCompanions.luau`. Bounded findWait and early return; hidden card default kept. Failed first then 3 OK; Play owed.
- **Round 11 (GirlCompanions refresh):** Owner `client/GirlCompanions.luau` and map copy. Pcall refresh, table guards, shared redraw and clean party key. Failed first then 3 OK; Play owed.
- **Round 12 (GirlCards saved):** Owner `server/GirlCards.luau` and map `Server/GirlCards.luau`. Saved normalization and clean party. Failed first then 1 OK; Play owed.
- **Round 13 (GirlCards setParty):** Owner `server/GirlCards.luau` and map copy. Table list guard, string ids, persist after push. Failed first then 1 OK; Play owed.
- **Round 14 (PhysicalMining Hits):** Owner `server/PhysicalMining.luau` and map `Server/PhysicalMining.luau`. Floor before finite check; infinity becomes 4. Failed first then 2 OK; Play owed.
- **Round 15 (PhysicalMining MineStr):** Owner `server/PhysicalMining.luau` and map copy. Floor before finite check; infinity resets 0. Failed first then 2 OK; Play owed.
- **Round 16 (Claim restorePlots):** Owner `server/Claim.luau` and map `Server/Claim.luau`. Owner, name and lastSeen validated. Failed first then 1 OK; Play owed.
- **Round 17 (FallSave deep gate):** Owner `server/FallSave.luau` and map `Server/FallSave.luau`. Past finite gate timestamp required. Failed first then 2 OK; Play owed.
- **Round 18 (Guidance QuestPrompt):** Owner `server/Guidance.luau` and map `Server/Guidance.luau`. Priority 10 before parenting; layout guards kept. Failed first then 2 OK; Play owed.
- **Round 19 (People.walkLoop):** Owner `server/People.luau` and map `Server/People.luau`. Waypoint and speed guards; flatUnit replaces flat.Unit. Failed first then 2 OK; Play owed.
- **Round 20 (Save retry):** Owner `server/Save.luau` and map `Server/Save.luau`. `retryPending` keeps newer pending and session revision in step and clears the retry badge only when clear. Failed first then 2 OK; Play owed.

## Close-out

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** the 20 tests failed first against current `main` before the fixes (38 tests: 22 failures, 2 errors, 1 skipped); after the fixes all 38 pass, 1 skipped (round 4 headless Luau needs `luau`, absent on this VM).
- **Changed:** 14 source files in BETA and their map copies, plus 20 test files rewritten/updated in place from the v794-restored base (`scripts/test/test_map_pass19_round1..20.py`).
- **Not touched:** Boofy's 13 read-only files, protected R6 files, movement/pickaxe sources, lighting sources (`DayCycle`, `MoodLight`, `RusticLook` dim look kept), `SAVE-LOCK.md`. No save, no publish.
- **Ledger:** 20 `map pass 19` rows replaced with this redo's faults and fixes, all `TEST ONLY`.

## TahaLaptop Studio Play walk-around proof (OWED)

Real Studio Play proof is owed on TahaLaptop Studio; this cloud chat has 0 real Play frames. Do one walk-around pass in a Studio Play session and record the result for each item:

1. **Spawn and mine-mouth sign:** spawn at the village, read the mine-mouth sign, no clipped or missing text, no orbit or jump before moving.
2. **Quest board and quest notice:** walk to the quest board; the notice reads clearly, the `Accept quest` prompt (G) outranks the `Talk` prompt on the quest giver (round 18), and E/G picks the quest.
3. **Left tracker:** the tracker shows the active quest step, fits beside the board notice and does not overlap the notices.
4. **HUD at 320 px:** at 320 x 568 check health, shards, left tracker, buttons and notices; none overlap, no text is clipped, the Deep Well Shards chip shows a clean whole number (round 5) and the evicted refusal refresh shows a clean balance (round 6).
5. **Doors:** walk up to both travel doors; the door prompt reads its destination, a refusal retries up to five attempts and then tells the truth (round 1), and the prompt is enabled for real destinations only.
6. **Plaza rim and floor edges:** walk the plaza rim and the seam floor edge; the floor slab sits flush with no NaN or floating slab (round 7) and the mine seam breaks after finite Hits/MineStr (rounds 14, 15).
7. **Save badge at spawn:** play, let a save refuse once, then let the background retry write; the retry badge clears to ready without waiting for the next save (round 20). Use a test profile only; never touch the live save with the lock held.
8. **Companion card:** the companion card is hidden at spawn; B toggles it on and off; no hang when card remotes are missing (round 10); card state and party do not error on bad data (rounds 11, 12, 13).
9. **NPC walk and talk:** quest-giving NPCs walk their loop without NaN snaps after a stall (round 19); talk and quest prompts are readable.
10. **Lighting:** keep the dim, hazy look; confirm no blown-out whites and no lighting change was needed. Do not resume lighting passes.
11. **Output:** zero red Output errors from a fresh Play boot to walking the route above.
