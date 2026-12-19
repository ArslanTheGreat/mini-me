# Map audit pass 52 (TEST ONLY)

Pass 52 is a 20-round non-mine map boot-safety and Output-cleanliness audit on main `b12488306` (pass 51 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is the boot path of the above-ground map modules: WaitForChild waits on paths another script creates, missing timeouts, guarded shared-module fallbacks, zero-player control probes, leftover warn calls on boot error paths and asset references. Fixes keep the look and game behaviour unchanged. No mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | `Clutter.luau` top-level require: Clutter required Roster at top level with an unbounded WaitForChild, so boot could hang if Shared/Roster arrived late. | Wrap the Roster require in pcall with 5 s waits on Shared and Roster and fall back to an empty table. | `test_map_pass52_round01` failed first then OK; `captures/map-audit-pass52/round-01/`. Studio Play owed. |
| 2 | `RusticForms.luau` top pcall TreeSpots: RusticForms waited on Shared/TreeSpots with no timeout inside its boot pcall, so a missing shared folder hung boot instead of falling back. | Add 5 s timeouts to the Shared and TreeSpots waits inside the pcall; the existing empty fallback still applies. | `test_map_pass52_round02` failed first then OK; `captures/map-audit-pass52/round-02/`. Studio Play owed. |
| 3 | `GreatTreeRoute.luau` top pcall TreeRoute: GreatTreeRoute waited on Shared/TreeRoute with no timeout inside its boot pcall, so a late shared folder hung boot instead of falling back. | Add 5 s timeouts to the Shared and TreeRoute waits inside the pcall; the existing stops fallback still applies. | `test_map_pass52_round03` failed first then OK; `captures/map-audit-pass52/round-03/`. Studio Play owed. |
| 4 | `ZoneLight.luau` top-level Shared/CaveLight: ZoneLight required Shared and CaveLight at top level with unbounded waits and no fallback, so a late shared module hung or red-errored boot. | Use a guarded 5 s wait for Shared and CaveLight and a quiet empty fallback with measure, pick and table. | `test_map_pass52_round04` failed first then OK; `captures/map-audit-pass52/round-04/`. Studio Play owed. |
| 5 | `TravelDoors.luau` top-level Shared: TravelDoors waited for the Shared folder with no timeout at top level, so a late Shared folder hung boot. | Wait for Shared with a 10 s timeout; the Config require keeps its pinned shape. | `test_map_pass52_round05` failed first then OK; `captures/map-audit-pass52/round-05/`. Studio Play owed. |
| 6 | `DayCycle.luau` start() ZoneLight: DayCycle waited for the ZoneLight sibling with no timeout inside its boot pcall, so a missing sibling hung the light start. | Wait for ZoneLight with a 5 s timeout inside the existing pcall. | `test_map_pass52_round06` failed first then OK; `captures/map-audit-pass52/round-06/`. Studio Play owed. |
| 7 | `FindTruth.luau` cardsModule() GirlCards: FindTruth waited for the GirlCards sibling with no timeout inside its boot pcall, so a missing sibling hung boot. | Wait for GirlCards with a 5 s timeout inside the existing pcall. | `test_map_pass52_round07` failed first then OK; `captures/map-audit-pass52/round-07/`. Studio Play owed. |
| 8 | `FloorPatch.luau` start() GirlCards: FloorPatch waited for the GirlCards sibling with no timeout inside its boot pcall, so a missing sibling hung the floor patch. | Wait for GirlCards with a 5 s timeout inside the existing pcall. | `test_map_pass52_round08` failed first then OK; `captures/map-audit-pass52/round-08/`. Studio Play owed. |
| 9 | `TownFolk.luau` top-level People: TownFolk required the People sibling with an unbounded top-level WaitForChild, so a late sibling hung boot. | Wait for People with a 5 s timeout. | `test_map_pass52_round09` failed first then OK; `captures/map-audit-pass52/round-09/`. Studio Play owed. |
| 10 | `BlockyBody.luau` top-level Config: BlockyBody required Config through an unbounded top-level WaitForChild on Shared, so a late shared folder hung the early avatar boot. | Add 10 s timeouts to the Shared and Config waits; BlockyLook loading is unchanged. | `test_map_pass52_round10` failed first then OK; `captures/map-audit-pass52/round-10/`. Studio Play owed. |
| 11 | `CuttingHouse.luau` Wallet(): CuttingHouse Wallet() waited for the Wallet sibling with no timeout, so a missing sibling hung the cut handler. | Wait for Wallet with a 5 s timeout. | `test_map_pass52_round11` failed first then OK; `captures/map-audit-pass52/round-11/`. Studio Play owed. |
| 12 | `CuttingHouse.luau` cut and probe Save waits: CuttingHouse cut and probe handlers waited for the Save sibling with no timeout, so a missing sibling hung the handler. | Add a 5 s timeout to all four Save sibling waits. | `test_map_pass52_round12` failed first then OK; `captures/map-audit-pass52/round-12/`. Studio Play owed. |
| 13 | `CuttingHouse.luau` card GirlCards waits: CuttingHouse bond and card handlers waited for the GirlCards sibling with no timeout, so a missing sibling hung the handler. | Add a 5 s timeout to all three GirlCards sibling waits. | `test_map_pass52_round13` failed first then OK; `captures/map-audit-pass52/round-13/`. Studio Play owed. |
| 14 | `CuttingHouse.luau` guidance Guidance wait: CuttingHouse guidance hook waited for the Guidance sibling with no timeout, so a missing sibling hung the hook. | Wait for Guidance with a 5 s timeout. | `test_map_pass52_round14` failed first then OK; `captures/map-audit-pass52/round-14/`. Studio Play owed. |
| 15 | `Claim.luau` save wrapper Save wait: Claim waited for the Save sibling with no timeout inside its save wrapper, so a missing sibling hung the claim save. | Wait for Save with a 5 s timeout. | `test_map_pass52_round15` failed first then OK; `captures/map-audit-pass52/round-15/`. Studio Play owed. |
| 16 | `CuttingHouse.luau` control probe zero players: CuttingHouse control probes read Players:GetPlayers()[1] and indexed who.Character with zero players, so a fresh server probe could throw on nil. | Add probeWho(player) with a Player type check and return false, "no player" in all eight probe actions. | `test_map_pass52_round16` failed first then OK; `captures/map-audit-pass52/round-16/`. Studio Play owed. |
| 17 | `UltimateBoot.luau` boot GirlUltimate warn: UltimateBoot warned in Output when GirlUltimate could not load on boot instead of skipping quietly. | Remove the warn and return quietly when the ultimate module is unavailable. | `test_map_pass52_round17` failed first then OK; `captures/map-audit-pass52/round-17/`. Studio Play owed. |
| 18 | `BlockyBody.luau` swapBody R6 warn: BlockyBody warned in Output when an R6 swap failed instead of failing quietly. | Remove the warn; swapBody already returns nil. | `test_map_pass52_round18` failed first then OK; `captures/map-audit-pass52/round-18/`. Studio Play owed. |
| 19 | `DeepGates.luau` start() missing prompt warn: DeepGates warned in Output when a gate prompt was missing at boot instead of skipping it quietly. | Remove the warn and continue to the next prompt quietly. | `test_map_pass52_round19` failed first then OK; `captures/map-audit-pass52/round-19/`. Studio Play owed. |
| 20 | `CuttingHouse.luau` GiveShards Wallet wait: The CuttingHouse GiveShards probe waited for the Wallet sibling with no timeout, so a missing sibling hung the probe. | Wait for Wallet with a 5 s timeout in the GiveShards probe. | `test_map_pass52_round20` failed first then OK; `captures/map-audit-pass52/round-20/`. Studio Play owed. |

## Asset and other-lane notes

- Asset references found in the above-ground map modules: `TravelDoors.luau` uses `rbxassetid://6895079853` for the rift hum, the same valid id used by the pickaxe hit clip; `CreatureLife.luau` uses the built-in `rbxasset://sounds/bass.wav`. No empty, wrong-case or obviously invalid asset id was found in the edited map modules, so none was changed. Wrong-sound semantics in `TravelDoors` is noted for Master, not an asset load error.
- `People.luau` warns on malformed NPC configs, rig failures and bad walk waypoints are pinned by the NPC lane tests (pass 30/31/36/38); they were left alone and are reported here for that lane.
- `FindTruth` and `BlockyBody` map copies carried extra guards from earlier passes; both pairs were based on the map copy so the guards stay and the pairs are byte-identical.
- No Boofy read-only file was involved. Any shop or place prop outside these modules was left alone.

## Checks

- Failing first: `Ran 20 tests in 0.006s FAILED (failures=20)` (`captures/map-audit-pass52/fail-first.log`).
- Focused pass 52: `Ran 20 tests in 0.003s OK` (`focused.log`); all 14 BETA/map pairs byte-identical (`cmp` OK).
- Own-lane pins: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.029s OK` (`own-lane.log`).
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1781 tests in 0.933s FAILED (failures=68, errors=1, skipped=825)`; 66 failures are prior outside-lane pins, 2 are the pass 49 pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 `GirlCompanions`, and the 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 41-52 or edited-module test failed (`map-suite.log`).
- Related checks: `test_travel_doors`, `test_blocky_look`, `test_blocky_body`, `test_lighting_writers` -> `Ran 45 tests OK (skipped=15)`.
- Fix/tests commit `145476651`; proof `captures/map-audit-pass52/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 52` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **Fresh Play boot Output:** press Play on a fresh server with zero players, then join; confirm Output has zero red errors and no new warnings from UltimateBoot, BlockyBody, DeepGates, ZoneLight, DayCycle, FindTruth, FloorPatch, TownFolk, Clutter, RusticForms, GreatTreeRoute, TravelDoors or CuttingHouse.
2. **Load order:** join straight after boot; confirm the map builds as before, the zone light/dark handoff still works, floor patch and find plinths still build, town folk still appear, and doors and rift hum still work.
3. **Cutting House control probes:** with one player joined, run the cutting control hooks (Mine, Cut, Bond, SaveNow, FaceSeam, LooseCore, GiveShards, GiveCore); confirm they still work, and that a probe with no player answers quietly instead of erroring.
4. **Claim save and travel doors:** claim a plot and let it save; use a travel door and confirm the save-before-teleport flow is unchanged.
5. **Mine untouched:** confirm the mine, mouth, seams, colours and payout were not changed, and check no red Output during normal play.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `68d1e87dd` (card audit pass 53 and pickaxe feel pass 89) was merged keeping both sides in `913d2c6df`; pass 52 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9549; after merge focused pass 52 `Ran 20 tests in 0.005s OK`, own-lane pins `Ran 180 tests in 0.036s OK`, map suite `Ran 1781 tests in 0.914s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 52 or edited-module failure. Proof ledger clean, `QUEUE OK`.

## Final origin merge 2

Origin/main `8d3214049` (pickaxe feel pass 90) was merged keeping both sides in `83a4da1f2`; pass 52 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9569; after merge focused pass 52 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 180 tests in 0.029s OK`, map suite `Ran 1781 tests in 0.843s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 52 or edited-module failure. Proof ledger clean, `QUEUE OK`.
