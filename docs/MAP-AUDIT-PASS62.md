# Map audit pass 62 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `8fec5f88b` after a fresh origin fetch (origin unchanged at `8fec5f88b`).
- **Fix/tests commit:** `1c3100dc6`; close commit `34aea8873`; fresh origin `0596b8e77` merged keeping both sides in `4b3d27e10`.
- **Status:** closed on branch; fresh origin `main` `0596b8e77` (pickaxe feel pass 104, NPC audit pass 59) merged keeping both sides in `4b3d27e10`, then origin `d6f338283` (card audit pass 70) merged keeping both sides in `670a30b71`; merged focused 20 OK, map suite 1981 OK (skipped=825); final count mirror 10575 (origin 10555 + 20). Push `HEAD:main` after final fresh origin fetch.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Death in the middle of a travel:** real `TravelDoors.luau` now resets per-player travel state on death or respawn (`CharacterRemoving` and `CharacterAdded`, with `watchRespawn` bound once for current and future players). `resetTravel` bumps the token so old delayed retries and settle checks are stale, and clears `lastTry`, `busy`, `tries` and `pendingPass`, setting `BETA_TravelState` to `idle`. Second copy in BETA is byte-identical; no mine block difference. Real proof fired death mid-travel while a retry and pending cue waited; after respawn the first press worked inside the old 8 s window with one travel and one sound, and the old delayed retry later did not travel or play. Logs: `captures/map-audit-pass62/traveldoors-death-proof.log`, `real-proof.log`.
2. **Refused pass and immediate real retry:** real `TravelDoors.luau` keeps the pending pass cue on a refused first call, so the 1 s accepted retry plays the cue once. The Flooded retry wait now uses `math.min(Cfg.floodDelay, Cfg.cooldown)` so a refusal never locks the player longer than the 8 second cooldown (was 15 s). Map and BETA copies are byte-identical; no mine block difference. Real proof showed refused pass silent, retry accepted with one cue, Flooded wait 8 and max lock 8. Logs: `captures/map-audit-pass62/traveldoors-refusal-proof.log`, `real-proof.log`.
3. **Travelling while the zone bed is loud:** map-only `ZoneSoundscape.luau` now listens to `BETA_TravelState`. On `trying` or `asked` it sets `travelMuted`, clears the active zone and stops every bed (`stop_all_beds`) before the teleport; on refusal it refreshes and restarts the standing bed once; a new place starts its own bed once. `refresh` still returns on `respawnHold` first and now also returns on `travelMuted`. ZoneSoundscape has no BETA copy. Real proof showed the loud 3-bed cinder set stop before travel, refused restore once, and new street place one bed once in one folder. Log: `captures/map-audit-pass62/zone-bed-travel-proof.log`.
4. **Five return trips back and forth:** map-only `ZoneSoundscape.luau` `stop()` now clears `travelMuted`, stops all beds and destroys every bed, while the module keeps one `HiddenGemsCinderBeds` folder. Five return trips (10 legs) between street place A and cinder place B stop the old bed before every teleport, start the new place bed once, leave zero leaked sounds, one folder, one bed in the folder and one clean active bed in the standing place. Real proof passed with `TRIPS=5`, `LEAKED SOUNDS: 0`, `EXTRA FOLDERS: 0`, `activeBedsAtEnd=1`. Log: `captures/map-audit-pass62/zone-five-trips-proof.log`.

## Checks

- Failing first: `captures/map-audit-pass62/fail-first.log` -> `Ran 20 tests in 0.007s FAILED (errors=20)`; all 20 tests failed before the proof logs.
- Focused pass 62: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real TravelDoors death proof: `PASS62 TRAVELDOORS DEATH PROOF OK` (`traveldoors-death-proof.log`).
- Real TravelDoors refusal proof: `PASS62 TRAVELDOORS REFUSAL PROOF OK` (`traveldoors-refusal-proof.log`).
- Real ZoneSoundscape travel proof: `PASS62 ZONE BED TRAVEL PROOF OK` (`zone-bed-travel-proof.log`).
- Real ZoneSoundscape five-trips proof: `PASS62 FIVE RETURN TRIPS PROOF OK` (`zone-five-trips-proof.log`).
- Pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `Ran 1981 tests in 0.946s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors. After merge of origin `0596b8e77` in `4b3d27e10`, merged focused 20 OK and merged map suite 1981 tests OK (skipped=825); pickaxe 104 focused 20 OK and NPC 59 focused 20 OK. TravelDoors map/BETA copies stay byte-identical; ZoneSoundscape map-only; PickaxeCarry and ToolOwn unchanged from origin.
- Luau parse check on edited TravelDoors and ZoneSoundscape files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10575 (origin 10555 + 20) before any late origin merge.
- 20 `map pass 62` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Origin merge

Fresh origin `main` advanced to `0596b8e77` (pickaxe feel pass 104, NPC audit pass 59 and their merges) before push. Merged keeping both sides in `4b3d27e10`: BOARD-BUFFY.md and plans/QUEUE-REPO.md keep both headings/updates, README.md has one clean count line 10555 (stale duplicate count lines from other lanes removed), progress.json keeps origin entries plus pass 62 entries. Merged pass 62 focused 20 OK, merged map suite 1981 tests OK (skipped=825), pickaxe 104 focused 20 OK, NPC 59 focused 20 OK. Final count mirror 10575 (origin 10555 + 20); origin base count was 10535. No TravelDoors conflict; origin changed no TravelDoors content; PickaxeCarry and ToolOwn match origin and were not edited by pass 62.

## Second origin merge (card audit pass 70)

Fresh origin `main` advanced again to `d6f338283` (card audit pass 70) before push. Merged keeping both sides in `670a30b71`; BOARD-BUFFY.md and plans/QUEUE-REPO.md keep both sides, progress.json keeps origin entries plus pass 62 entries, README has one clean count line. Merged pass 62 focused 20 OK, merged map suite 1981 tests OK (skipped=825), card 70 focused 20 OK; earlier pickaxe 104 and NPC 59 focused 20 OK each. Final count mirror 10575 (origin 10555 + 20) (origin 10555 + 20 unique pass 62 tests). TravelDoors stays map/BETA byte-identical; ZoneSoundscape map-only; PickaxeCarry and ToolOwn unchanged from origin.

## Remaining map-suite failures

None on this tree. Map suite is green at 1981 tests OK (skipped=825).

## Open items for owner in Studio Play

1. **Death mid-travel:** die during a door travel; after respawn confirm the door works first try and no stale sound or cooldown remains.
2. **Refusal and retry:** cause a refused pass, retry at once; confirm no lock longer than 8 s and one pass cue on the accepted retry.
3. **Zone bed during travel:** travel while the zone bed is loud; confirm the old bed stops and the new place starts one clean bed.
4. **Five return trips:** make five return trips between two places; confirm no leaked sound, no extra folder and one clean bed.
5. **Owed:** pass 61 and earlier Studio Play checklists plus one real TahaLaptop Studio Play proof.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules and real data tables. No save, no publish. TEST ONLY.
