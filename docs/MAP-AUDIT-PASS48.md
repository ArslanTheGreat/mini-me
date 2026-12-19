# Map audit pass 48 (TEST ONLY)

Pass 48 is a 20-round non-mine interaction-flow audit on main `2e5c54a4a` (pass 47 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is what the player does with their feet and hands at map objects: walk onto the Claim plot, claim pad and collect pad; stand at the Cutting House bench and board; use the Wellmouth and map travel doors; read the carved sign; and leave prompts clean after walking away, dying, teleporting or rejoining. Work is in `Claim`, `CuttingHouse`, `TravelDoors` and `Clutter`. No prop joint or mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | Claim.luau: Claim enabled the collect prompt when pending Shards existed but no owner was online, so other players saw a Collect prompt that did nothing. | Enable the collect prompt only when the owner player is present. | `test_map_pass48_round01` failed first then OK; `captures/map-audit-pass48/round-01/`. Studio Play owed. |
| 2 | Claim.luau: Leaving the game left the plot collect prompt enabled on screen for other players. | Disable collectPrompt when the owner leaves. | `test_map_pass48_round02` failed first then OK; `captures/map-audit-pass48/round-02/`. Studio Play owed. |
| 3 | Claim.luau: A returning owner with pending Shards from 60 seconds or less offline never got the collect prompt turned back on. | Call setPendingText on every join so the collect prompt and pending count refresh. | `test_map_pass48_round03` failed first then OK; `captures/map-audit-pass48/round-03/`. Studio Play owed. |
| 4 | Claim.luau: A restored owned plot kept the Claim plot prompt and the UNCLAIMED sign while the owner was offline. | Disable claimPrompt and collectPrompt on restore and set the owner sign line. | `test_map_pass48_round04` failed first then OK; `captures/map-audit-pass48/round-04/`. Studio Play owed. |
| 5 | Claim.luau: Pending between 0.5 and 0.99 Shards enabled "Collect 0" and paid 0. | Require a whole Shard (floor(pending) >= 1) to enable, show and pay a collect. | `test_map_pass48_round05` failed first then OK; `captures/map-audit-pass48/round-05/`. Studio Play owed. |
| 6 | Claim.luau: Claim.collect cleared pending before DeepWell.addDust, so a failed payout lost the Shards and still returned true. | Pay first; on failure keep pending, refresh text and return false. Pay out amount and keep the fraction on success. | `test_map_pass48_round06` failed first then OK; `captures/map-audit-pass48/round-06/`. Studio Play owed. |
| 7 | Claim.luau: Claim_Pending stayed at the old number on the HUD after a successful collect. | Set Claim_Pending to 0 after payout and when pending is cleared. | `test_map_pass48_round07` failed first then OK; `captures/map-audit-pass48/round-07/`. Studio Play owed. |
| 8 | Claim.luau: The Claim prompt radius of 14 reached the neighbouring collect pad and beyond. | Set claimPrompt MaxActivationDistance to 6 for the 8 x 5 pad. | `test_map_pass48_round08` failed first then OK; `captures/map-audit-pass48/round-08/`. Studio Play owed. |
| 9 | Claim.luau: The Collect prompt radius of 14 reached the claim pad. | Set collectPrompt MaxActivationDistance to 4 for the 4 x 3 pad. | `test_map_pass48_round09` failed first then OK; `captures/map-audit-pass48/round-09/`. Studio Play owed. |
| 10 | CuttingHouse.luau: The Cutting bench prompt ignored line of sight, so it showed through the board and from behind the bench. | Set RequiresLineOfSight true and name the prompt CutPrompt. | `test_map_pass48_round10` failed first then OK; `captures/map-audit-pass48/round-10/`. Studio Play owed. |
| 11 | CuttingHouse.luau: The prompt HoldDuration used raw Economy.cutHoldSeconds with no finite or non-negative guard. | Use safeNumber(Economy.cutHoldSeconds, 0.35) and fall back when negative. | `test_map_pass48_round11` failed first then OK; `captures/map-audit-pass48/round-11/`. Studio Play owed. |
| 12 | CuttingHouse.luau: A queued prompt press after death or a teleport could cut with no live character. | Refuse with "no character" unless a live Humanoid exists. | `test_map_pass48_round12` failed first then OK; `captures/map-audit-pass48/round-12/`. Studio Play owed. |
| 13 | CuttingHouse.luau: Two overlapping cut flows could start for one player while the first was saving. | Add a per-player cutting busy guard and clear it from one done helper on every return path. | `test_map_pass48_round13` failed first then OK; `captures/map-audit-pass48/round-13/`. Studio Play owed. |
| 14 | CuttingHouse.luau: A failed Glimmer wallet add was ignored, so the cut still reported the Glimmer and saved. | Check the Glimmer add; roll back Shards, restore the core and refuse the cut. | `test_map_pass48_round14` failed first then OK; `captures/map-audit-pass48/round-14/`. Studio Play owed. |
| 15 | TravelDoors.luau: A failed save before travel left the cooldown running and blocked the next press. | Clear lastTry before finish on a failed save. | `test_map_pass48_round15` failed first then OK; `captures/map-audit-pass48/round-15/`. Studio Play owed. |
| 16 | TravelDoors.luau: A refused or settled travel attempt kept the cooldown, blocking the next press. | Clear lastTry in finish when the attempt ends. | `test_map_pass48_round16` failed first then OK; `captures/map-audit-pass48/round-16/`. Studio Play owed. |
| 17 | TravelDoors.luau: Arrival did not hold the door prompt cooldown, so an arrival press could bounce a player back through the door. | Set lastTry to os.clock() on arrival as a grace period. | `test_map_pass48_round17` failed first then OK; `captures/map-audit-pass48/round-17/`. Studio Play owed. |
| 18 | TravelDoors.luau: Arrival zeroed linear velocity but left angular velocity alive. | Zero AssemblyAngularVelocity on arrival. | `test_map_pass48_round18` failed first then OK; `captures/map-audit-pass48/round-18/`. Studio Play owed. |
| 19 | TravelDoors.luau: The two Wellmouth doors stand 14 studs apart with a 12-stud prompt radius, so both prompts showed at once and at the arrival point. | Set the prompt activation distance to 6 so each prompt belongs to the door at hand from either side. | `test_map_pass48_round19` failed first then OK; `captures/map-audit-pass48/round-19/`. Studio Play owed. |
| 20 | Clutter.luau: The carved sign looked interactable but had no read prompt. | Add a front-side SignPrompt Read action at 7 studs with line of sight true on the sign board (non-colliding, CanQuery true) and an HG_SignRead response. | `test_map_pass48_round20` failed first then OK; `captures/map-audit-pass48/round-20/`. Studio Play owed. |

## Checks

- Failing first: `Ran 20 tests in 0.010s FAILED (failures=20)` (`captures/map-audit-pass48/fail-first.log`).
- Focused pass 48: `Ran 20 tests in 0.003s OK` (`focused.log`); all 4 BETA/map pairs byte-identical (`Claim`, `CuttingHouse`, `TravelDoors`, `Clutter`).
- Own-lane pins: `test_map_pass41*` to `test_map_pass48*` -> `Ran 160 tests in 0.022s OK` (`own-lane.log`); stale pin refreshed in `test_map_pass39_round12`.
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1701 tests in 0.910s FAILED (failures=66, errors=1, skipped=825)`; all failures and the error are pre-existing outside-lane pins and no pass 41-48 or edited-module test failed (`map-suite.log`).
- Fix/tests commit `6676e5a9d`; proof `captures/map-audit-pass48/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 48` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **Claim plot and pads:** walk onto the claim pad and collect pad; confirm only the right prompt shows on each pad, claiming completes once, a second visit does not double-claim or re-show the claim prompt, a restored owner plot shows the owner sign and no claim prompt, and Collect pays only a whole Shard and clears the pending count. Confirm the collect prompt is off for other players when the owner is offline or has left.
2. **Claim payout failure safety:** simulate a failed payout and confirm pending Shards stay on the plot; simulate a Glimmer refusal at the Cutting House and confirm the core and Shards come back.
3. **Cutting House:** stand at the bench and cutting board; confirm the Cut prompt appears only from the front side at a sensible distance, the hold starts and finishes once, a rapid second press is refused, and the pass 46/47 plinth and bench collision do not block the approach.
4. **Travel doors and signs:** walk both Wellmouth doors and the map door pairs; confirm prompts work from both sides, only the door at hand shows a prompt, one press travels once, arrival stands on the floor without spin or immediate bounce back, and a failed save or refusal lets the next press work. Read the carved sign from the front at the plaza junction; confirm the Read prompt appears at 7 studs, a response shows, and there is no prompt from the back.
5. **Prompt cleanup and mine untouched:** walk away, die, teleport and rejoin at Claim, Cutting House, travel doors and carved sign; confirm no interaction prompt stays on screen; confirm the mine, mine mouth, seams, colours and payout were not changed and check zero red Output from a fresh Play boot.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `52ac9c6f3` (card audit pass 49, pickaxe feel pass 83) was merged keeping both sides in `01849d94f`; pass 48 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9229 in `README.md` and `projects/hidden-gems/progress.json`; after the merge focused pass 48 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 160 tests in 0.028s OK`, map suite `Ran 1701 tests in 1.091s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.
