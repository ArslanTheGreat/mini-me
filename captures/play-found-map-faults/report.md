# Play-found map faults proof (TEST ONLY)

Source report: `captures/studio-play-walkaround/report.md` (real Studio Play on BETA v828).
Main at start: `00a7ea182`. Fix/test commit: `caa3689ca`.
0 Studio Play frames, no Studio, no save, no publish. SAVE-LOCK.md and Boofy's read-only files untouched.

## Faults fixed on current main

1. **Grade III seam card and Shards (prompt path).** `MiningService.reward` built a random-tier/grade core and paid no Shards. Fix: read the seam `Grade`/`GradeName`/`GradeNumber` (number or roman letter), force the core grade and label, pay the seam tier Shards through `DeepWell.addDust`, call `Guidance.seamBroke`, and set `BETA_Shards` via the wallet push. Same seam shard table (`Config.economy.shardsPerTier`) as the strike path.
2. **Mica Vale card over the FOLLOW THE BEAMS board at spawn.** `GirlCompanions.OFFSETS[1]` moved from `CFrame.new(3.2, 3.4, 4.4)` to `CFrame.new(5.6, 1.2, 4.4)`; `cardsOn = true` stays. BETA and map copies edited together.

Test: `scripts/test/test_play_fault_fixes.py`.
- Fail-first on HEAD source (`fail-first.log`): `Ran 2 tests ... FAILED (failures=2)`; Grade III core was grade II / no Shards, lead card x 3.2 not >= 5.6.
- After fix (`pass.log`): `Ran 2 tests ... OK`.
- Related existing tests: `python3 -m unittest test_light_pass3 test_deep_gates test_world_pass5_round12 test_card_companions_default test_map_pass8_round19 test_starter_rock test_map_pass5_round2`: `Ran 30 tests ... OK (skipped=5)`.
- Pairs: `cmp projects/hidden-gems-beta/src/server/MiningService.luau projects/hidden-gems/Server/MiningService.luau` OK; `cmp projects/hidden-gems-beta/src/client/GirlCompanions.luau projects/hidden-gems/Client/GirlCompanions.luau` OK.
- Note: `scripts.test.test_map_pass5_round9` has 2 pre-existing failures on HEAD (`mine_str`/quiet regrow shim); verified unchanged with HEAD source restored.

## Faults already fixed on current main (skipped)

1. **Trail rail block:** west rail gap (4 studs at zc, posts skipped in gap) and ground path are in `VillageCavern.luau` from `859a7fc4e` (local Studio lane, brightness pass 3 / walk-around fixes); BETA and map copies both carry it.
2. **Ring Gate descend prompt:** `DeepGates.luau` handles `DescendPrompt`/`AscendPrompt`, added at `7c6b41dc7`; test `test_deep_gates` OK.
3. **Ground mine-mouth sign:** `MineMouth.Mine sign` SurfaceGui `MINE` text added in `VillageCavern.luau` at `859a7fc4e`.
4. **RushHud overlap:** line y 352, carry y 400 in `RushHud.luau` at `859a7fc4e`.
5. **Quest board accept toast:** `Guidance.accept` sends `Quest already active: ...` when already accepted at spawn, added at `edf827665`.
6. **Stale NEXT header (`TIMBER WORKINGS 0/11` / Lost Meridian no count):** lives in Boofy read-only `VillageSnipeHud.luau`; logged on `BOARD-BOOFY.md` (lines 218 and 226) and not edited.

## Still needs Studio Play

One real Studio Play on BETA v828 after pushing `MiningService.luau` and `GirlCompanions.luau` into Edit: break a Grade III dark seam with the E prompt and check the card says Grade III and Shards rise; check the Mica card no longer covers FOLLOW THE BEAMS at spawn.
