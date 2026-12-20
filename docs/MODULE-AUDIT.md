# Module Audit - Pass 114 (TEST ONLY)

Date: 2026-12-20. Command: `python3 scripts/test/luau_module_audit.py`.
Combined command: `python3 scripts/luau_audits.py` (runs parse audit then module audit; final line is one `LUAU AUDITS OK` or `LUAU AUDITS FAIL` line; currently `LUAU AUDITS FAIL` because the known movement parse faults and these module faults remain).
Capture log: `captures/pickaxe-feel-pass114/module-audit.log`.
Scope: every `.luau` file under `projects/hidden-gems-beta` and `projects/hidden-gems` (553 files). TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Five movement parse faults stay untouched and are reported only in `docs/PARSE-AUDIT.md`.

`SUMMARY files=553 clean_modules=547 fault_modules=6 requires_checked=938 dynamic_skipped=21 external=2 faults=5 missing=4 case=0 duplicate=1 fixed=0 left=5 unused=225`

## Source trees used by the audit

- beta: `src/shared` -> `ReplicatedStorage.Shared`; `src/server` -> `ServerScriptService.BetaServer`; six top-level files `GemGrowth`, `GemkinMine`, `OreArt`, `OreBreak`, `OreRevamp`, `Outfitters` -> `ServerScriptService.<name>` (their own `script.Parent.BetaServer` requires and the map `Server/Top` copies show this placement); `src/client` -> `StarterPlayer.StarterPlayerScripts.BetaClient`; `src/starter/FieldBag.luau` -> `StarterPlayer.StarterPlayerScripts.FieldBag`.
- map-flat (HL/LM map copies): `Shared` -> `ReplicatedStorage.Shared`; `Server` -> `ServerScriptService.BetaServer`; `Server/Top` -> `ServerScriptService.<name>`; `Client` -> `StarterPlayer.StarterPlayerScripts.BetaClient`; `Client/Top` -> `StarterPlayer.StarterPlayerScripts.<name>`.
- map-src (Glasswater map source): `src/shared` -> `ReplicatedStorage.Shared`; `src/server` -> `ServerScriptService.Server`; `src/client` -> `StarterPlayer.StarterPlayerScripts.Client`.
- archive: `extracted/village/scripts/NN_<path__parts>.luau` -> the path parts split from the file name.
- tests use relative string requires and are checked against disk; `tools/probe` files use the beta tree; `@lune` imports are external (2). Truly variable or function-return require expressions are listed as `SKIP dynamic` (21 lines) in the capture log; they are not counted as clean project targets.

## 1. Clean modules (547)

547 of 553 `.luau` files have no module-require fault. They are the 547 `MODULE CLEAN` lines in `captures/pickaxe-feel-pass114/module-audit.log`; summary field `clean_modules=547` is `553 files - 6 fault modules`. Clean here means module references only; the five parse faults in `docs/PARSE-AUDIT.md` are a separate parse audit and the movement files stay untouched.

- Source: `MODULE CLEAN` lines in the capture log; `SUMMARY ... clean_modules=547`.
- Fault-module sources: 2 missing-target files plus 2 guarded optional missing-target files and the 2-file duplicate pair make 6 files marked `MODULE FAULT`.

## 2. Faults fixed in this pass (0)

0 faults fixed. No source file was edited; no source change was possible in the owned files without touching movement, live-only, mine/Gemkin or map-layout source, or changing behaviour. The require text has no case or path typo that resolves to an existing file. Protected files (movement, mine, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, protected tier files) were not edited. Behaviour is the same.

- Source: `SUMMARY ... fixed=0 left=5`; no player source diff in this pass; fault list below is exactly the 5 `FAULT` lines in the capture log.

## 3. Faults left for the owner (5)

All 5 faults are left for the owner; none was edited. File paths are from the capture log `FAULT` lines. `case-mismatch` faults: 0.

1. `projects/hidden-gems/Client/BetaClientLink.luau:125` - **missing-target** `StarterPlayer.StarterPlayerScripts.BetaClient.MoveR6Layer` via `require(script.Parent:WaitForChild("MoveR6Layer", 20))`. Map-flat has no `Client/MoveR6Layer.luau`; beta has `projects/hidden-gems-beta/src/client/MoveR6Layer.luau`. The require is inside a guarded `pcall` and the target is a movement file; owner decides whether to copy the movement file to map. Not edited (movement and behaviour guard).
2. `projects/hidden-gems/Server/Boot.luau:122` - **missing-target** `ServerScriptService.BetaServer.Party` via `require(script.Parent.Party)`. `Party` is named as a live-only script in `docs/GEMKINS.md`; no repo file exists. The require is inside a guarded `pcall`; owner decides whether the map boot copy should keep the optional live-only hook or get a repo module. Not edited.
3. `projects/hidden-gems/Server/Top/GemkinMine.luau:17` - **missing-target** `ReplicatedStorage.Shared.GemkinMining` via `pcall(require, gemkinMiningModule)` where `gemkinMiningModule = Shared:FindFirstChild("GemkinMining")`. Map-flat has no `Shared/GemkinMining.luau`; beta has `projects/hidden-gems-beta/src/shared/GemkinMining.luau`. Guarded optional require; mine/Gemkin area untouched; owner decides whether map gets the module.
4. `projects/hidden-gems/Shared/GemkinPools.luau:21` - **missing-target** `ReplicatedStorage.Shared.GemkinMining` via `pcall(require, miningModule)` where `miningModule = script.Parent:FindFirstChild("GemkinMining")`. The file comment says the map tree has no `Shared.GemkinMining` module and `Roster` carries `girl.mining`; guarded as optional. Owner decides whether map gets the module or the optional probe is kept. Not edited.
5. `projects/hidden-gems/Shared/Mining.luau` and `projects/hidden-gems/src/shared/Mining.luau` (line n/a for both) - **duplicate-name** for `ReplicatedStorage.Shared.Mining`. Map-flat `Shared/Mining.luau` (6096 bytes, sha256 `9bca8a4b...`) and map-src `src/shared/Mining.luau` (11829 bytes, sha256 `4b488938...`) are different live sources in two map layouts that resolve to the same virtual module name. Owner decides how to separate or rename the layouts; either deletion or rename would change behaviour, so both stay untouched.

## 4. Modules nothing requires (225)

225 of 553 `.luau` files are not the target of any project `require`: the 225 `UNUSED` lines in `captures/pickaxe-feel-pass114/module-audit.log`; summary field `unused=225` is `553 files - 328 distinct referenced files`. This list includes every walked `.luau` file (entry scripts, tests, probes, archive scripts and the Lune helper), grouped here by folder with stems; the full relative paths are the `UNUSED` lines in the log.

- `projects/hidden-gems-beta/extracted/village/scripts` (33): `01_Workspace__Tools__Chest_Acceleration_Coil__Script`, `02_Workspace__Tools__Chest_Acceleration_Coil__Script__ChestLocalScript`, `03_Workspace__Tools__Chest_Acceleration_Coil__Reward__Acceleration_Coil__Script`, `04_Workspace__Tools__Chest_Invisibility_Cloak__Script`, `05_Workspace__Tools__Chest_Invisibility_Cloak__Script__ChestLocalScript`, `06_Workspace__Tools__Chest_Invisibility_Cloak__Reward__InvisibilityCloak__Script`, `07_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__Script`, `08_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__InitSpawnScript`, `09_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__SpawnScript`, `10_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__ReadMe`, `11_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__FireFly__RemoveScript`, `12_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__FireFly__GlowScript`, `13_Workspace__Tools__Chest_Firefly__Reward__Firefly_Jar__FireFlySwarm__FireFly__MoveScript`, `14_Workspace__Tools__Chest_Firefly__Script`, `15_Workspace__Tools__Chest_Firefly__Script__ChestLocalScript`, `16_Workspace__Tools__Chest_Gravity_Coil__Script`, `17_Workspace__Tools__Chest_Gravity_Coil__Script__ChestLocalScript`, `18_Workspace__Tools__Chest_Gravity_Coil__Reward__GravityCoil__Script`, `19_Workspace__Tools__Chest_Cyclotron__Reward__Cyclotron__LocalScript`, `20_Workspace__Tools__Chest_Cyclotron__Reward__Cyclotron__Script`, `21_Workspace__Tools__Chest_Cyclotron__Script`, `22_Workspace__Tools__Chest_Cyclotron__Script__ChestLocalScript`, `23_Workspace__Tools__Chest_Teleport__Script`, `24_Workspace__Tools__Chest_Teleport__Script__ChestLocalScript`, `25_Workspace__Tools__Chest_Teleport__Reward__Teleport__Script`, `26_Workspace__Tools__Chest_Teleport__Reward__Teleport__LocalScript`, `28_Workspace__Cabins__StarterCabin__Chest_Lantern__Reward__Lantern__Script`, `29_Workspace__Cabins__StarterCabin__Chest_Lantern__Script`, `30_Workspace__Cabins__StarterCabin__Chest_Lantern__Script__ChestLocalScript`, `31_StarterPlayer__StarterPlayerScripts__BetaClient__HUD`, `32_StarterPlayer__StarterPlayerScripts__BetaClient__Loadout`, `38_ServerScriptService__BetaServer__Boot`, `40_ServerScriptService__BetaServer__GateLinks`
- `projects/hidden-gems-beta/scripts/rig` (3): `guard`, `pickaxe_tests`, `tool_tests`
- `projects/hidden-gems-beta/src/client` (36): `BagClient`, `BetaClientLink`, `CreatureIdle`, `DeepWellClient`, `FootDust`, `FootIK`, `GearPanel`, `GemkinPanel`, `GirlCardsClient`, `GirlCompanions`, `GuidanceHud`, `GuidePanel`, `HGFootIK`, `HudButtons`, `HudClient`, `MineLifeClient`, `OreHealthClient`, `PhotoHelper`, `PhotoModeClient`, `PickaxeClient`, `PickaxeJuiceClient`, `PlayerMoves`, `QualityClient`, `RushHud`, `SprintBar`, `SprintWind`, `ToolInput`, `TravelDoorsClient`, `TreeDepthClient`, `UltimateBar`, `UndergroundLight`, `VillageReveal`, `VillageSnipeHud`, `WalletHud`, `WorldMotion`, `WorldMotionClient`
- `projects/hidden-gems-beta/src/server` (14): `DebugProbe`, `FindGround`, `FindTruth`, `FloorPatch`, `MineMap`, `PickaxeOwn`, `RouteScan`, `SeamRush`, `Shop`, `UltimateBoot`, `VaultDress`, `VaultFix`, `VaultSurfaces`, `VillageCavern`
- `projects/hidden-gems-beta/src/shared` (8): `Chibi`, `GemkinData`, `MovementClips`, `PickaxeIK`, `PickaxeMotorChain`, `RigPart`, `WalkClip`, `Zones`
- `projects/hidden-gems-beta/tests` (3): `grade.spec`, `nodes.spec`, `wallet.spec`
- `projects/hidden-gems-beta/tools/probe` (19): `anchor`, `bench`, `bond`, `fall`, `identity`, `loop3`, `move`, `move2`, `p100rig`, `p84`, `p84b`, `p85`, `p89`, `p95`, `p95drops`, `p96falls`, `p97falls`, `p98rig`, `place-detail`
- `projects/hidden-gems/Client` (40): `BagClient`, `BetaClientLink`, `Chibi`, `CreatureIdle`, `DeepWellClient`, `FootDust`, `FootIK`, `GearPanel`, `GemkinPanel`, `GirlCardsClient`, `GirlCompanions`, `GuidanceHud`, `GuidePanel`, `HGFootIK`, `HGReadout`, `HUD`, `HudButtons`, `HudClient`, `Loadout`, `MineLifeClient`, `PhotoHelper`, `PhotoModeClient`, `PickaxeClient`, `PickaxeJuiceClient`, `PlayerMoves`, `QualityClient`, `RideClient`, `RushHud`, `SprintBar`, `SprintWind`, `ToolInput`, `TravelDoorsClient`, `TreeDepthClient`, `UltimateBar`, `UndergroundLight`, `VillageReveal`, `VillageSnipeHud`, `WalletHud`, `WorldMotion`, `WorldMotionClient`
- `projects/hidden-gems/Client/Top` (3): `HG_TravelDoorsClient`, `OreTeamInput`, `TravelDoorsClient`
- `projects/hidden-gems/Server` (8): `Boot`, `DebugProbe`, `FindTruth`, `FloorPatch`, `GateLinks`, `PickaxeOwn`, `RouteScan`, `UltimateBoot`
- `projects/hidden-gems/Server/Top` (10): `HG_BetaServerStart`, `HG_ClearBlockers`, `HG_DeepGate`, `HG_Hollow_Sway`, `HG_OreDamage`, `HG_ReturnToTown`, `HG_TravelDoors`, `HG_Warp`, `NeckGuard`, `OreStart`
- `projects/hidden-gems/Shared` (11): `Chibi`, `GemkinData`, `HGDebug`, `HG_WriteProbe`, `MapOre`, `MovementClips`, `PickaxeIK`, `PickaxeMotorChain`, `RigPart`, `WalkClip`, `Zones`
- `projects/hidden-gems/assets/original/pickaxe-swing` (1): `rbxmx-to-rbxm`
- `projects/hidden-gems/src/client` (1): `Main.client`
- `projects/hidden-gems/src/server` (1): `Main.server`
- `projects/hidden-gems/tests` (34): `Abyss.spec`, `AirControl.spec`, `ArchipelagoLayout.spec`, `AssetForge.spec`, `AssetForgeRuntime.spec`, `Atlas.spec`, `Cards.spec`, `CrownPlan.spec`, `Cutscenes.spec`, `DayCycle.spec`, `Deepworks.spec`, `DescentPlan.spec`, `Juice.spec`, `LivingWorld.spec`, `Mining.spec`, `MuseGirl.spec`, `MuseLayout.spec`, `MuseSpotlight.spec`, `Muses.spec`, `Persistence.spec`, `PropAssets.spec`, `SaveRules.spec`, `SceneryAssets.spec`, `Sfx.spec`, `Showcase.spec`, `SkyLayout.spec`, `SoundAssets.spec`, `StartScreen.spec`, `StartScreenLayout.spec`, `Tools.spec`, `Vehicles.spec`, `Wildlife.spec`, `WildsLayout.spec`, `WorldPlan.spec`

## Where each value came from

| Value | Source |
| --- | --- |
| 553 files walked | `luau_files()` scan of both project roots; 553 `MODULE` lines and `SUMMARY ... files=553` in `captures/pickaxe-feel-pass114/module-audit.log` |
| 547 clean modules | 547 `MODULE CLEAN` lines; `SUMMARY ... clean_modules=547` |
| 6 fault modules | 6 `MODULE FAULT` lines; `SUMMARY ... fault_modules=6` |
| 938 project requires checked | `SUMMARY ... requires_checked=938` |
| 21 dynamic requires skipped | 21 `SKIP dynamic` lines and `SUMMARY ... dynamic_skipped=21` |
| 2 external imports | `@lune` string requires; `SUMMARY ... external=2` |
| 5 faults left (4 missing, 1 duplicate, 0 case) | 4 `FAULT missing-target` lines, 1 `FAULT duplicate-name` line, 0 `FAULT case-mismatch` lines; `SUMMARY ... faults=5 missing=4 case=0 duplicate=1` |
| 0 faults fixed | no source edit; `SUMMARY ... fixed=0` |
| 225 modules nothing requires | 225 `UNUSED` lines; `SUMMARY ... unused=225` |
| Parse audit context | `docs/PARSE-AUDIT.md` and `captures/pickaxe-feel-pass113/luau-parse-audit.log`: 553 files, 548 clean, 5 movement faults |

## Scope and guards

- No player source, protected file, card art, Gemkin data or ladder changed. No behaviour changed.
- Movement files `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` not edited; the five movement parse faults are left to the owner.
- Mine files, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` and protected tier files untouched.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish.
- Combined command note is in `docs/BUCK-HANDOFF.md`: `python3 scripts/luau_audits.py`.

## Close-out

Pass 114 is TEST ONLY: audit script, combined runner, tests, captures, doc and close-out only. `proof_ledger.py --check` passes. `queue_check` passes (`QUEUE OK`). Count mirror is 11338 (updated after fresh origin merge note below). 20 `pickaxe feel pass 114` TEST ONLY ledger rows.

- Fail-first: `Ran 20 tests ... FAILED (failures=20)` in `captures/pickaxe-feel-pass114/logs/fail-first.txt`.
- After audit, doc and links: `Ran 20 tests ... OK` in `captures/pickaxe-feel-pass114/logs/tests.txt`.
- Module log: `captures/pickaxe-feel-pass114/module-audit.log`: `SUMMARY files=553 clean_modules=547 fault_modules=6 requires_checked=938 dynamic_skipped=21 external=2 faults=5 missing=4 case=0 duplicate=1 fixed=0 left=5 unused=225`.
- Combined log: `captures/pickaxe-feel-pass114/luau-audits.log`: final line `LUAU AUDITS FAIL` (parse 5 known movement faults, module 5 faults).
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Boofy's HUD files untouched. Movement files untouched.

## Merge note

Merged fresh origin main `1eeb1d148` (card audit pass 78, map audit pass 69 and NPC audit pass 67) into pickaxe feel pass 114 keeping both sides in `ad7cf3c8c`: board headings, handoff, current state and where-we-are are the union, progress checks deduped, README refreshed by `maintain.py --write --tests 11238`. The 553 `.luau` files and module audit results are unchanged: 547 clean modules, 6 fault modules, 5 faults left (4 missing-target, 0 case-mismatch, 1 duplicate-name), 225 modules nothing requires. Count mirror after merge is 11278. Second fresh origin main `42362e9e3` (card audit pass 79) merged keeping both sides in `457932afd`; merged count mirror 11258. Third fresh origin main `21e398e38` (NPC audit pass 68) merged keeping both sides in `f39ecf167`; merged count mirror 11318.
