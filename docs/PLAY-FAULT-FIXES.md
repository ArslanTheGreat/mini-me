# PLAY-FAULT-FIXES

Repo-side fixes for the real Studio Play map walk-around faults (`captures/studio-play-walkaround/report.md`, BETA v828). Main at start `00a7ea182`. TEST ONLY, 0 Studio Play frames, no save, no publish.

| # | Fault | State on current main | Evidence |
| --- | --- | --- | --- |
| 1 | Mine trail rail block (`VillageCavern.Walkway rail`, posts, `Portal post`, `Post brace`) | Already fixed on main at `859a7fc4e`: west rail gap 4 studs around zc and posts skipped in the gap; BETA/map copies carry it. Skipped. | `VillageCavern.luau` walkway; `test_light_pass3` OK |
| 2 | Ring Gate `DescendPrompt` never shows/triggers | Already fixed on main at `7c6b41dc7`: `DeepGates.luau` wires `DescendPrompt`/`AscendPrompt`. Skipped. | `DeepGates.luau`; `test_deep_gates` OK |
| 3 | Grade III seam drops Grade I / Tier 1 card and `BETA_Shards` stays 0 | **Fixed here at `caa3689ca`.** Prompt path `MiningService.reward` now uses seam `Grade`/`GradeName`/`GradeNumber`, forces core grade/label to the seam grade, pays `Config.economy.shardsPerTier[SeamTier]` through `DeepWell.addDust` (so `BETA_Shards` updates) and calls `Guidance.seamBroke`. BETA/map `MiningService.luau` byte-identical. | `scripts/test/test_play_fault_fixes.py` fails first (grade II / no Shards), passes after; `captures/play-found-map-faults/` |
| 4 | No ground mine-mouth sign | Already fixed on main at `859a7fc4e`: `MineMouth.Mine sign` SurfaceGui with `MINE` text. Skipped. | `VillageCavern.luau` buildMouth; `test_light_pass3` OK |
| 5 | RushHud line overlaps FIELD GUIDE button and quest panel | Already fixed on main at `859a7fc4e`: `RushLine` y 352, `CarryLine` y 400. Skipped. | `RushHud.luau`; `test_map_pass8_round19` OK |
| 6 | Quest board accept toast does not change (already accepted at spawn) | Already fixed on main at `edf827665`: `Guidance.accept` sends `Quest already active: ...`. Skipped. | `Guidance.luau`; `test_world_pass5_round12` OK |
| 7 | Mica Vale card overlaps FOLLOW THE BEAMS board at spawn | **Fixed here at `caa3689ca`.** Lead companion card offset `OFFSETS[1]` moved from `(3.2, 3.4, 4.4)` to `(5.6, 1.2, 4.4)` in BETA and map `GirlCompanions.luau`; `cardsOn = true` kept. | `scripts/test/test_play_fault_fixes.py` fails first (x 3.2), passes after; `captures/play-found-map-faults/` |
| 8 | Stale NEXT header (`TIMBER WORKINGS 0/11`; Lost Meridian no count) | Boofy read-only `VillageSnipeHud.luau`; not edited. Logged on `BOARD-BOOFY.md` lines 218 and 226. | `BOARD-BOOFY.md` |

## Real test output (`caa3689ca`)

Fail-first (HEAD source restored):
```
Ran 2 tests in 0.006s
FAILED (failures=2)
... BAD seam grade III core says grade III, got II
... AssertionError: 3.2 not greater than or equal to 5.6
```
After fix:
```
python3 -m unittest scripts.test.test_play_fault_fixes -v
Ran 2 tests in 0.010s
OK
```
Related:
```
python3 -m unittest test_light_pass3 test_deep_gates test_world_pass5_round12 test_card_companions_default test_map_pass8_round19 test_starter_rock test_map_pass5_round2
Ran 30 tests in 0.009s
OK (skipped=5)
```
Pairs:
```
cmp projects/hidden-gems-beta/src/server/MiningService.luau projects/hidden-gems/Server/MiningService.luau -> OK
cmp projects/hidden-gems-beta/src/client/GirlCompanions.luau projects/hidden-gems/Client/GirlCompanions.luau -> OK
```

## Still needs Studio Play

One real Studio Play after pushing the two edited files into BETA Edit: break a Grade III dark seam with E and confirm the grade card says III and `BETA_Shards` rises; check the Mica card no longer covers the FOLLOW THE BEAMS board at spawn. Also recheck the stale NEXT header once Boofy fixes `VillageSnipeHud.luau`.
