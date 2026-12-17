# V794 vs latest main audit (pre-complete-restore)

Place: BETA `102583151469622`, saved v794. Compare base: latest `origin/main` commit `6b0df42f` before the
complete v794 restore. This page records the audit before the restore; Master then ordered a complete v794
restore, so every BETA source file in the both-different group was restored to v794. GitHub history keeps the old commits.

## Counts

- **both, identical**: 43
- **both, different**: 105
- **v794 only (place-only / Boofy not in BETA src)**: 15
- **place-only outside BETA repo src**: 78
- **Main BETA src scripts missing from v794**: 3
- **Total scripts in v794 place**: 241

## Main BETA src scripts missing from v794 (removed by complete v794 restore)

| repo path | main bytes | commit that added it | recommendation |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` | 20691 | 19ddf322 Buffy / Pickaxe carry: sling pickaxe over right shoulder while moving, right fist grip only while swinging (TEST ONLY) | remove; not in v794 |
| `projects/hidden-gems-beta/src/server/MoodLight.luau` | 7410 | 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) | remove; not in v794 |
| `projects/hidden-gems-beta/src/shared/CreatureKinds.luau` | 953 | 180ace49 BUCK (Buffy) / Map audit pass 8 rounds 1 to 20: one fault per round, tests only | remove; not in v794 |

## Flagged v794 scripts

### v794-only scripts not in BETA src (place-only / Boofy files; kept untouched)

- `ReplicatedStorage.Shared.GemkinMining` (v794 14402 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.Boot` (v794 4182 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.GateLinks` (v794 3445 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.Guide` (v794 7006 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.Inventory` (v794 6321 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.ItemVisuals` (v794 8747 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.Party` (v794 6462 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.PlaceLinks` (v794 456 bytes; not copied into BETA src; Boofy/place-only file kept)
- `ServerScriptService.BetaServer.Ride` (v794 16143 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.Chibi` (v794 13324 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.HUD` (v794 663 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.HudNotices` (v794 5463 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.Loadout` (v794 1092 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.MoveR6Layer` (v794 59335 bytes; not copied into BETA src; Boofy/place-only file kept)
- `StarterPlayer.StarterPlayerScripts.BetaClient.RideClient` (v794 3960 bytes; not copied into BETA src; Boofy/place-only file kept)

### Place-only scripts outside BETA repo src (not stored in BETA src)

- `ServerScriptService.GemGrowth` (4998 bytes)
- `ServerScriptService.GemkinMine` (13163 bytes)
- `ServerScriptService.HG_ClearBlockers` (1655 bytes)
- `ServerScriptService.HG_OreDamage` (3897 bytes)
- `ServerScriptService.HG_Warp` (4461 bytes)
- `ServerScriptService.NeckGuard` (1622 bytes)
- `ServerScriptService.OreArt` (3240 bytes)
- `ServerScriptService.OreBreak` (8395 bytes)
- `ServerScriptService.OreRevamp` (18620 bytes)
- `ServerScriptService.OreStart` (89 bytes)
- `ServerScriptService.Outfitters` (13586 bytes)
- `ServerScriptService.TravelDoors` (14111 bytes)
- `ServerStorage.HG_Retired.AreaLight_retired_1797035801` (7945 bytes)
- `ServerStorage.HG_Retired.AreaLight_retired_1797036138` (8402 bytes)
- `ServerStorage.HG_Retired.CardArtIds_retired_1797044573` (958 bytes)
- `ServerStorage.HG_Retired.CardArtIds_retired_1797046941` (954 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797037943` (18627 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797038450` (20336 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797038922` (20558 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797040989` (20558 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797043006` (21244 bytes)
- `ServerStorage.HG_Retired.CardArt_retired_1797047294` (21600 bytes)
- `ServerStorage.HG_Retired.Chibi_retired_1797030634` (17603 bytes)
- `ServerStorage.HG_Retired.Chibi_retired_1797030998` (18541 bytes)
- `ServerStorage.HG_Retired.Chibi_retired_1797035059` (18715 bytes)
- `ServerStorage.HG_Retired.Config_retired_1797054393` (8082 bytes)
- `ServerStorage.HG_Retired.DayCycle_retired_1797036137` (9238 bytes)
- `ServerStorage.HG_Retired.DayCycle_retired_1797036567` (9615 bytes)
- `ServerStorage.HG_Retired.DayCycle_retired_1797038451` (9668 bytes)
- `ServerStorage.HG_Retired.DayCycle_retired_1797039271` (11592 bytes)
- `ServerStorage.HG_Retired.DebugProbe_retired_1797033516` (22026 bytes)
- `ServerStorage.HG_Retired.GirlCards_retired_1797040990` (15724 bytes)
- `ServerStorage.HG_Retired.MineLifeClient_retired_1797030635` (15836 bytes)
- `ServerStorage.HG_Retired.MineLifeClient_retired_1797033517` (15836 bytes)
- `ServerStorage.HG_Retired.PickaxeOwn_retired_1797033518` (4293 bytes)
- `ServerStorage.HG_Retired.Roster_retired_1797030390` (22512 bytes)
- `ServerStorage.HG_Retired.Roster_retired_1797035802` (22512 bytes)
- `ServerStorage.HG_Retired.RusticLook_retired_1797035800` (35204 bytes)
- `ServerStorage.HG_Retired.ServerGuard_retired_1797042546` (7000 bytes)
- `ServerStorage.HG_Retired.Tools_retired_1797035060` (11069 bytes)
- `ServerStorage.HG_Retired.TravelDoors_retired_1797053283` (12055 bytes)
- `ServerStorage.HG_Retired.TravelDoors_retired_1797054394` (12473 bytes)
- `ServerStorage.HG_Retired.UndergroundLight_retired_1797038452` (2711 bytes)
- `ServerStorage.HG_Retired.VillageCavern_retired_1797033522` (45037 bytes)
- `ServerStorage.HG_Retired.VillageCavern_retired_1797052669` (45267 bytes)
- `StarterPlayer.StarterCharacter.Animate` (15630 bytes)
- `StarterPlayer.StarterPlayerScripts.OreTeamInput` (1255 bytes)
- `StarterPlayer.StarterPlayerScripts.TravelDoorsClient` (2245 bytes)
- `Workspace.Cabins.StarterCabin.Chest_Lantern.Reward.Lantern.Configurations` (199 bytes)
- `Workspace.Cabins.StarterCabin.Chest_Lantern.Reward.Lantern.Script` (1281 bytes)
- `Workspace.Cabins.StarterCabin.Chest_Lantern.Script` (3212 bytes)
- `Workspace.Cabins.StarterCabin.Chest_Lantern.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Acceleration_Coil.Reward.Acceleration Coil.Script` (1451 bytes)
- `Workspace.Tools.Chest_Acceleration_Coil.Script` (3212 bytes)
- `Workspace.Tools.Chest_Acceleration_Coil.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Cyclotron.Reward.Cyclotron.LocalScript` (2367 bytes)
- `Workspace.Tools.Chest_Cyclotron.Reward.Cyclotron.Script` (146 bytes)
- `Workspace.Tools.Chest_Cyclotron.Script` (3212 bytes)
- `Workspace.Tools.Chest_Cyclotron.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.GlowScript` (1447 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.MoveScript` (338 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.RemoveScript` (367 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.InitSpawnScript` (495 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.ReadMe` (770 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.SpawnScript` (430 bytes)
- `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.Script` (673 bytes)
- `Workspace.Tools.Chest_Firefly.Script` (3212 bytes)
- `Workspace.Tools.Chest_Firefly.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Gravity_Coil.Reward.GravityCoil.Script` (2877 bytes)
- `Workspace.Tools.Chest_Gravity_Coil.Script` (3212 bytes)
- `Workspace.Tools.Chest_Gravity_Coil.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Invisibility_Cloak.Reward.InvisibilityCloak.Script` (1755 bytes)
- `Workspace.Tools.Chest_Invisibility_Cloak.Script` (3212 bytes)
- `Workspace.Tools.Chest_Invisibility_Cloak.Script.ChestLocalScript` (400 bytes)
- `Workspace.Tools.Chest_Teleport.Reward.Teleport.LocalScript` (1432 bytes)
- `Workspace.Tools.Chest_Teleport.Reward.Teleport.Script` (173 bytes)
- `Workspace.Tools.Chest_Teleport.Script` (3212 bytes)
- `Workspace.Tools.Chest_Teleport.Script.ChestLocalScript` (400 bytes)

### Main smaller than v794 among both-different scripts (possible lost content)

Count: 2
- `server/People.luau`: main 14519 vs v794 17373 (-2854 bytes) -> restore v794 (done)
- `server/TownDresser.luau`: main 1064 vs v794 9741 (-8677 bytes) -> restore v794 (done)

## Complete table (all scripts in v794 place)

| v794 place path | repo path | map copy | status | main bytes | v794 bytes | delta | commits after v794 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ReplicatedStorage.Shared.BlockyLook` | `projects/hidden-gems-beta/src/shared/BlockyLook.luau` | `projects/hidden-gems/Shared/BlockyLook.luau` | DIFF | 1076 | 1022 | +54 |  |
| `ReplicatedStorage.Shared.CardArt` | `projects/hidden-gems-beta/src/shared/CardArt.luau` | `projects/hidden-gems/Shared/CardArt.luau` | DIFF | 27949 | 22097 | +5852 | 8ac215d3 Buffy / Card look redesign pass 230: bolder frame and real card anatomy on CardArt plus framed description page |
| `ReplicatedStorage.Shared.CardArtIds` | `projects/hidden-gems-beta/src/shared/CardArtIds.luau` | `projects/hidden-gems/Shared/CardArtIds.luau` | SAME | 1068 | 1068 | +0 |  |
| `ReplicatedStorage.Shared.CaveLight` | `projects/hidden-gems-beta/src/shared/CaveLight.luau` | `projects/hidden-gems/Shared/CaveLight.luau` | DIFF | 10042 | 8904 | +1138 |  |
| `ReplicatedStorage.Shared.Chibi` | `projects/hidden-gems-beta/src/shared/Chibi.luau` | `projects/hidden-gems/Shared/Chibi.luau` | SAME | 18877 | 18877 | +0 |  |
| `ReplicatedStorage.Shared.CloseButton` | `projects/hidden-gems-beta/src/shared/CloseButton.luau` | `projects/hidden-gems/Shared/CloseButton.luau` | SAME | 1393 | 1393 | +0 |  |
| `ReplicatedStorage.Shared.Config` | `projects/hidden-gems-beta/src/shared/Config.luau` | `projects/hidden-gems/Shared/Config.luau` | DIFF | 23690 | 23377 | +313 |  |
| `ReplicatedStorage.Shared.GemkinData` | `projects/hidden-gems-beta/src/shared/GemkinData.luau` | `projects/hidden-gems/Shared/GemkinData.luau` | SAME | 3380 | 3380 | +0 |  |
| `ReplicatedStorage.Shared.GemkinGuidebook` | `projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau` | `projects/hidden-gems/Shared/GemkinGuidebook.luau` | SAME | 2517 | 2517 | +0 | 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ReplicatedStorage.Shared.GemkinMining` | `projects/hidden-gems-beta/src/shared/GemkinMining.luau` | `` | ONLY_IN_V794_REPO | 0 | 14402 | -14402 |  |
| `ReplicatedStorage.Shared.GemkinPools` | `projects/hidden-gems-beta/src/shared/GemkinPools.luau` | `projects/hidden-gems/Shared/GemkinPools.luau` | DIFF | 17604 | 16458 | +1146 | 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ReplicatedStorage.Shared.GradeLabel` | `projects/hidden-gems-beta/src/shared/GradeLabel.luau` | `projects/hidden-gems/Shared/GradeLabel.luau` | DIFF | 1939 | 1757 | +182 |  |
| `ReplicatedStorage.Shared.HudLayout` | `projects/hidden-gems-beta/src/shared/HudLayout.luau` | `projects/hidden-gems/Shared/HudLayout.luau` | SAME | 22016 | 22016 | +0 | 292ba78a Buffy / Round 14: finish source sync, board entry and lock release |
| `ReplicatedStorage.Shared.Landing` | `projects/hidden-gems-beta/src/shared/Landing.luau` | `projects/hidden-gems/Shared/Landing.luau` | SAME | 10666 | 10666 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 1c6eeea1 ArslanTheGreat / Movement audit pass 21 round 18: Landing landed falls back to root velocity when state.fallSpe; acf3b71c ArslanTheGreat / Movement audit pass 20 round 16: Landing sanitizes corrupted death counter (TEST ONLY); +3 more |
| `ReplicatedStorage.Shared.LocomotionSet` | `projects/hidden-gems-beta/src/shared/LocomotionSet.luau` | `projects/hidden-gems/Shared/LocomotionSet.luau` | SAME | 5506 | 5506 | +0 |  |
| `ReplicatedStorage.Shared.Mining` | `projects/hidden-gems-beta/src/shared/Mining.luau` | `projects/hidden-gems/Shared/Mining.luau` | SAME | 2191 | 2191 | +0 |  |
| `ReplicatedStorage.Shared.MoveClip` | `projects/hidden-gems-beta/src/shared/MoveClip.luau` | `projects/hidden-gems/Shared/MoveClip.luau` | SAME | 15317 | 15317 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; ca08969a Buffy / Movement audit pass 22 round 12: MoveClip pose and upgradePose guard a non-table direction argument (TE; 896618c5 ArslanTheGreat / Movement audit pass 21 round 17: MoveClip.phaseStep guards huge finite speed and dt overflow (; +2 more |
| `ReplicatedStorage.Shared.MovePose` | `projects/hidden-gems-beta/src/shared/MovePose.luau` | `projects/hidden-gems/Shared/MovePose.luau` | SAME | 25199 | 25199 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); ed019f6b Buffy / Movement audit pass 22 round 03: speed bank and turn bank add and hip Z bank clamps to 14 in MovePose a; +10 more |
| `ReplicatedStorage.Shared.MovementClips` | `projects/hidden-gems-beta/src/shared/MovementClips.luau` | `projects/hidden-gems/Shared/MovementClips.luau` | SAME | 2191 | 2191 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 2614aab0 Buffy / Movement audit pass 18 round 05: MovementClips finite choose (TEST ONLY) |
| `ReplicatedStorage.Shared.Parkour` | `projects/hidden-gems-beta/src/shared/Parkour.luau` | `projects/hidden-gems/Shared/Parkour.luau` | SAME | 20234 | 20234 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); 344dab77 Buffy / Movement audit pass 22 round 11: Parkour mantle climb values sanitized and Parkour.clear refuses non-ta; +22 more |
| `ReplicatedStorage.Shared.Pickaxe` | `projects/hidden-gems-beta/src/shared/Pickaxe.luau` | `projects/hidden-gems/Shared/Pickaxe.luau` | DIFF | 15934 | 15070 | +864 | 9557341c BUCK / Pickaxe pass 18 round 06: Pickaxe.grip requires a BasePart Right Arm (TEST ONLY); c0ff1ef6 BUCK / Pickaxe pass 18 round 05: Pickaxe.fit refuses an overflowing scale factor (TEST ONLY); e2e0f14e ArslanTheGreat / Pickaxe pass 16 round 02: Pickaxe.cooldown rejects a non-finite or non-positive tier gap (TEST; +2 more |
| `ReplicatedStorage.Shared.PickaxeClip` | `projects/hidden-gems-beta/src/shared/PickaxeClip.luau` | `projects/hidden-gems/Shared/PickaxeClip.luau` | DIFF | 20027 | 17947 | +2080 | 61a3d231 ArslanTheGreat / Pickaxe pass 16 round 11: PickaxeClip.patternStep normalizes a corrupted nextStage before the ; b0a78125 ArslanTheGreat / Pickaxe pass 15 round 12: PickaxeClip pattern functions refuse a non-table state (TEST ONLY); b140dc62 ArslanTheGreat / Pickaxe pass 14 round 16: PickaxeClip resets an active stage above the pattern count (TEST ONL; +3 more |
| `ReplicatedStorage.Shared.PickaxeHit` | `projects/hidden-gems-beta/src/shared/PickaxeHit.luau` | `projects/hidden-gems/Shared/PickaxeHit.luau` | DIFF | 3372 | 3217 | +155 | 72ea18b7 BUCK / Pickaxe pass 17 round 01: PickaxeHit.powerOf rejects an infinite power or requirement (TEST ONLY) |
| `ReplicatedStorage.Shared.PickaxeIK` | `projects/hidden-gems-beta/src/shared/PickaxeIK.luau` | `projects/hidden-gems/Shared/PickaxeIK.luau` | SAME | 1104 | 1104 | +0 |  |
| `ReplicatedStorage.Shared.PickaxeJuice` | `projects/hidden-gems-beta/src/shared/PickaxeJuice.luau` | `projects/hidden-gems/Shared/PickaxeJuice.luau` | DIFF | 6556 | 6274 | +282 | f89fe916 ArslanTheGreat / Pickaxe pass 11 round 02: PickaxeJuice.hitPoints rejects an infinite pick (TEST ONLY); c9d07a68 ArslanTheGreat / Pickaxe pass 11 round 01: PickaxeJuice.isRare rejects an infinite grade (TEST ONLY) |
| `ReplicatedStorage.Shared.PickaxeLadder` | `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` | `projects/hidden-gems/Shared/PickaxeLadder.luau` | DIFF | 7832 | 7699 | +133 | 59241482 BUCK / Pickaxe pass 18 round 04: PickaxeLadder.row maps an infinite index to row 1 (TEST ONLY) |
| `ReplicatedStorage.Shared.PickaxeMotorChain` | `projects/hidden-gems-beta/src/shared/PickaxeMotorChain.luau` | `projects/hidden-gems/Shared/PickaxeMotorChain.luau` | SAME | 904 | 904 | +0 |  |
| `ReplicatedStorage.Shared.PickaxeSwing` | `projects/hidden-gems-beta/src/shared/PickaxeSwing.luau` | `projects/hidden-gems/Shared/PickaxeSwing.luau` | DIFF | 33011 | 23291 | +9720 | f0558b19 BUCK / Pickaxe pass 18 round 03: PickaxeSwing.attach refuses a Handle with a non-finite Transparency (TEST ONLY; fcd0aed2 ArslanTheGreat / Pickaxe pass 16 round 08: PickaxeCarry, PickaxeSwing and MineLifeClient treat Humanoid.SeatPar; e5c6b961 ArslanTheGreat / Pickaxe pass 16 round 07: PickaxeSwing.attach and PickaxeCarry.attach refuse a dead or non-fin; +29 more |
| `ReplicatedStorage.Shared.PickaxeTiers` | `projects/hidden-gems-beta/src/shared/PickaxeTiers.luau` | `projects/hidden-gems/Shared/PickaxeTiers.luau` | DIFF | 4968 | 4817 | +151 | dcced418 BUCK / Pickaxe pass 17 round 02: PickaxeTiers.forPick rejects an infinite pick level (TEST ONLY) |
| `ReplicatedStorage.Shared.RigPart` | `projects/hidden-gems-beta/src/shared/RigPart.luau` | `projects/hidden-gems/Shared/RigPart.luau` | SAME | 979 | 979 | +0 |  |
| `ReplicatedStorage.Shared.Roster` | `projects/hidden-gems-beta/src/shared/Roster.luau` | `projects/hidden-gems/Shared/Roster.luau` | DIFF | 49515 | 22740 | +26775 |  |
| `ReplicatedStorage.Shared.Seams` | `projects/hidden-gems-beta/src/shared/Seams.luau` | `projects/hidden-gems/Shared/Seams.luau` | SAME | 5569 | 5569 | +0 |  |
| `ReplicatedStorage.Shared.SprintStamina` | `projects/hidden-gems-beta/src/shared/SprintStamina.luau` | `projects/hidden-gems/Shared/SprintStamina.luau` | SAME | 3485 | 3485 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; a65b1258 ArslanTheGreat / Movement audit pass 20 round 05: SprintStamina sanitizes corrupted state (TEST ONLY); a28d6c5c Buffy / Movement audit pass 18 round 04: SprintStamina finite dt and multiplier (TEST ONLY) |
| `ReplicatedStorage.Shared.StancePose` | `projects/hidden-gems-beta/src/shared/StancePose.luau` | `projects/hidden-gems/Shared/StancePose.luau` | SAME | 3790 | 3790 | +0 |  |
| `ReplicatedStorage.Shared.Tools` | `projects/hidden-gems-beta/src/shared/Tools.luau` | `projects/hidden-gems/Shared/Tools.luau` | SAME | 11773 | 11773 | +0 |  |
| `ReplicatedStorage.Shared.TreeRoute` | `projects/hidden-gems-beta/src/shared/TreeRoute.luau` | `projects/hidden-gems/Shared/TreeRoute.luau` | SAME | 801 | 801 | +0 |  |
| `ReplicatedStorage.Shared.TreeSpots` | `projects/hidden-gems-beta/src/shared/TreeSpots.luau` | `projects/hidden-gems/Shared/TreeSpots.luau` | SAME | 7707 | 7707 | +0 |  |
| `ReplicatedStorage.Shared.Ultimate` | `projects/hidden-gems-beta/src/shared/Ultimate.luau` | `projects/hidden-gems/Shared/Ultimate.luau` | DIFF | 6329 | 5999 | +330 |  |
| `ReplicatedStorage.Shared.WalkClip` | `projects/hidden-gems-beta/src/shared/WalkClip.luau` | `projects/hidden-gems/Shared/WalkClip.luau` | SAME | 10266 | 10266 | +0 |  |
| `ReplicatedStorage.Shared.WalletLogic` | `projects/hidden-gems-beta/src/shared/WalletLogic.luau` | `projects/hidden-gems/Shared/WalletLogic.luau` | DIFF | 3133 | 2725 | +408 |  |
| `ReplicatedStorage.Shared.Zones` | `projects/hidden-gems-beta/src/shared/Zones.luau` | `projects/hidden-gems/Shared/Zones.luau` | SAME | 2772 | 2772 | +0 |  |
| `ServerScriptService.BetaServer.AreaLight` | `projects/hidden-gems-beta/src/server/AreaLight.luau` | `projects/hidden-gems/Server/AreaLight.luau` | DIFF | 9432 | 8944 | +488 | dd8e5819 ArslanTheGreat / Lighting pass 2 round 11: AreaLight Seam glow 1.4 -> 1.1 (TEST ONLY); 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.BibleSweep` | `projects/hidden-gems-beta/src/server/BibleSweep.luau` | `projects/hidden-gems/Server/BibleSweep.luau` | DIFF | 13115 | 12975 | +140 |  |
| `ServerScriptService.BetaServer.BlockyBody` | `projects/hidden-gems-beta/src/server/BlockyBody.luau` | `projects/hidden-gems/Server/BlockyBody.luau` | DIFF | 9480 | 9371 | +109 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes |
| `ServerScriptService.BetaServer.Boot` | `projects/hidden-gems-beta/src/server/Boot.luau` | `projects/hidden-gems/Server/Boot.luau` | ONLY_IN_V794_REPO | 0 | 4182 | -4182 |  |
| `ServerScriptService.BetaServer.CastRigs` | `projects/hidden-gems-beta/src/server/CastRigs.luau` | `projects/hidden-gems/Server/CastRigs.luau` | DIFF | 5564 | 4790 | +774 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes |
| `ServerScriptService.BetaServer.Claim` | `projects/hidden-gems-beta/src/server/Claim.luau` | `projects/hidden-gems/Server/Claim.luau` | DIFF | 29872 | 27187 | +2685 | ec8284b0 ArslanTheGreat / Lighting pass 2 round 9: Claim plot pads muted (226,196,140 -> 140,112,82; 255,214,120 -> 146,; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.Clutter` | `projects/hidden-gems-beta/src/server/Clutter.luau` | `projects/hidden-gems/Server/Clutter.luau` | DIFF | 20633 | 20452 | +181 |  |
| `ServerScriptService.BetaServer.CreatureLife` | `projects/hidden-gems-beta/src/server/CreatureLife.luau` | `projects/hidden-gems/Server/CreatureLife.luau` | DIFF | 20995 | 20513 | +482 |  |
| `ServerScriptService.BetaServer.CreatureShells` | `projects/hidden-gems-beta/src/server/CreatureShells.luau` | `projects/hidden-gems/Server/CreatureShells.luau` | DIFF | 6215 | 3688 | +2527 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.CreatureSkin` | `projects/hidden-gems-beta/src/server/CreatureSkin.luau` | `projects/hidden-gems/Server/CreatureSkin.luau` | DIFF | 5115 | 4815 | +300 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `ServerScriptService.BetaServer.CuttingHouse` | `projects/hidden-gems-beta/src/server/CuttingHouse.luau` | `projects/hidden-gems/Server/CuttingHouse.luau` | DIFF | 17680 | 14896 | +2784 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.DayCycle` | `projects/hidden-gems-beta/src/server/DayCycle.luau` | `projects/hidden-gems/Server/DayCycle.luau` | DIFF | 13525 | 12454 | +1071 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 965b6648 ArslanTheGreat / Lighting pass 2 round 1: Noon air is denser, hazier and warmer (day keys 9.0, 12.0, 15.0) (TES; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `ServerScriptService.BetaServer.DebugProbe` | `projects/hidden-gems-beta/src/server/DebugProbe.luau` | `projects/hidden-gems/Server/DebugProbe.luau` | DIFF | 22713 | 22713 | +0 | 196682db ArslanTheGreat / Map walk-around pass 17: 20 Studio Play rounds on fixed lighting, 3 map faults fixed in Play; ec22f10f ArslanTheGreat / wip: pass 17 vault landing move |
| `ServerScriptService.BetaServer.DeepWell` | `projects/hidden-gems-beta/src/server/DeepWell.luau` | `projects/hidden-gems/Server/DeepWell.luau` | DIFF | 25623 | 23748 | +1875 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; +2 more |
| `ServerScriptService.BetaServer.FallRig` | `projects/hidden-gems-beta/src/server/FallRig.luau` | `projects/hidden-gems/Server/FallRig.luau` | DIFF | 2314 | 2244 | +70 |  |
| `ServerScriptService.BetaServer.FallSave` | `projects/hidden-gems-beta/src/server/FallSave.luau` | `projects/hidden-gems/Server/FallSave.luau` | DIFF | 10989 | 9283 | +1706 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 55183493 ArslanTheGreat / Merge origin/main into pass 17: keep pass 18 hasGround + walkway, boards/docs both sides; 196682db ArslanTheGreat / Map walk-around pass 17: 20 Studio Play rounds on fixed lighting, 3 map faults fixed in Play; +3 more |
| `ServerScriptService.BetaServer.FindGround` | `projects/hidden-gems-beta/src/server/FindGround.luau` | `projects/hidden-gems/Server/FindGround.luau` | DIFF | 4185 | 3371 | +814 | 96286ff7 Buffy / Map floor and seam real faults: solid floors, non-colliding decoration, queryable patches and start-roc |
| `ServerScriptService.BetaServer.FindTruth` | `projects/hidden-gems-beta/src/server/FindTruth.luau` | `projects/hidden-gems/Server/FindTruth.luau` | DIFF | 4575 | 4505 | +70 |  |
| `ServerScriptService.BetaServer.FloorPatch` | `projects/hidden-gems-beta/src/server/FloorPatch.luau` | `projects/hidden-gems/Server/FloorPatch.luau` | DIFF | 3598 | 2542 | +1056 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 196682db ArslanTheGreat / Map walk-around pass 17: 20 Studio Play rounds on fixed lighting, 3 map faults fixed in Play; ec22f10f ArslanTheGreat / wip: pass 17 vault landing move; +1 more |
| `ServerScriptService.BetaServer.GateLinks` | `projects/hidden-gems-beta/src/server/GateLinks.luau` | `projects/hidden-gems/Server/GateLinks.luau` | ONLY_IN_V794_REPO | 0 | 3445 | -3445 |  |
| `ServerScriptService.BetaServer.GirlCards` | `projects/hidden-gems-beta/src/server/GirlCards.luau` | `projects/hidden-gems/Server/GirlCards.luau` | DIFF | 17331 | 16432 | +899 | b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.GirlGear` | `projects/hidden-gems-beta/src/server/GirlGear.luau` | `projects/hidden-gems/Server/GirlGear.luau` | DIFF | 24130 | 20099 | +4031 |  |
| `ServerScriptService.BetaServer.GirlUltimate` | `projects/hidden-gems-beta/src/server/GirlUltimate.luau` | `projects/hidden-gems/Server/GirlUltimate.luau` | DIFF | 16360 | 15253 | +1107 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes |
| `ServerScriptService.BetaServer.GreatTreeRoute` | `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` | `projects/hidden-gems/Server/GreatTreeRoute.luau` | DIFF | 8449 | 8369 | +80 | 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `ServerScriptService.BetaServer.Guidance` | `projects/hidden-gems-beta/src/server/Guidance.luau` | `projects/hidden-gems/Server/Guidance.luau` | DIFF | 32016 | 25500 | +6516 | 169cf66e BUCK / Merge branch 'main' of https://github.com/ArslanTheGreat/mini-me into freebuff/eb10c5489d9257d11b5c1630; d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; +4 more |
| `ServerScriptService.BetaServer.Guide` | `projects/hidden-gems-beta/src/server/Guide.luau` | `projects/hidden-gems/Server/Guide.luau` | ONLY_IN_V794_REPO | 0 | 7006 | -7006 |  |
| `ServerScriptService.BetaServer.HoleGrid` | `projects/hidden-gems-beta/src/server/HoleGrid.luau` | `projects/hidden-gems/Server/HoleGrid.luau` | DIFF | 2944 | 2690 | +254 | 96286ff7 Buffy / Map floor and seam real faults: solid floors, non-colliding decoration, queryable patches and start-roc |
| `ServerScriptService.BetaServer.Hoverboard` | `projects/hidden-gems-beta/src/server/Hoverboard.luau` | `projects/hidden-gems/Server/Hoverboard.luau` | DIFF | 7025 | 5466 | +1559 | 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.Inventory` | `projects/hidden-gems-beta/src/server/Inventory.luau` | `projects/hidden-gems/Server/Inventory.luau` | ONLY_IN_V794_REPO | 0 | 6321 | -6321 |  |
| `ServerScriptService.BetaServer.ItemVisuals` | `projects/hidden-gems-beta/src/server/ItemVisuals.luau` | `projects/hidden-gems/Server/ItemVisuals.luau` | ONLY_IN_V794_REPO | 0 | 8747 | -8747 |  |
| `ServerScriptService.BetaServer.MineAir` | `projects/hidden-gems-beta/src/server/MineAir.luau` | `projects/hidden-gems/Server/MineAir.luau` | DIFF | 8436 | 7328 | +1108 | b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.MineLife` | `projects/hidden-gems-beta/src/server/MineLife.luau` | `projects/hidden-gems/Server/MineLife.luau` | DIFF | 35649 | 33636 | +2013 | e82da2da BUCK / Pickaxe pass 18 round 14: MineLife clears an infinite HG_RootUntil root timer (TEST ONLY); 95bff743 BUCK / Pickaxe pass 18 round 13: MineLife.healthOf falls back to full health on an infinite Mine_Health (TEST O; 3c6889ed BUCK / Pickaxe pass 18 round 12: MineLife.playerHit refuses a non-finite or non-number Health player (TEST ONLY; +6 more |
| `ServerScriptService.BetaServer.MineMap` | `projects/hidden-gems-beta/src/server/MineMap.luau` | `projects/hidden-gems/Server/MineMap.luau` | DIFF | 4003 | 3894 | +109 |  |
| `ServerScriptService.BetaServer.MiningService` | `projects/hidden-gems-beta/src/server/MiningService.luau` | `projects/hidden-gems/Server/MiningService.luau` | DIFF | 14809 | 14247 | +562 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; f579eb64 ArslanTheGreat / Pickaxe pass 11 round 19: MiningService.onPrompt rejects infinite Hits and MineStr (TEST ONLY); +1 more |
| `ServerScriptService.BetaServer.Nodes` | `projects/hidden-gems-beta/src/server/Nodes.luau` | `projects/hidden-gems/Server/Nodes.luau` | SAME | 1334 | 1334 | +0 |  |
| `ServerScriptService.BetaServer.NpcTalk` | `projects/hidden-gems-beta/src/server/NpcTalk.luau` | `projects/hidden-gems/Server/NpcTalk.luau` | DIFF | 7943 | 5276 | +2667 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes |
| `ServerScriptService.BetaServer.OreNodes` | `projects/hidden-gems-beta/src/server/OreNodes.luau` | `projects/hidden-gems/Server/OreNodes.luau` | DIFF | 5035 | 3795 | +1240 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.Party` | `projects/hidden-gems-beta/src/server/Party.luau` | `` | ONLY_IN_V794_REPO | 0 | 6462 | -6462 |  |
| `ServerScriptService.BetaServer.People` | `projects/hidden-gems-beta/src/server/People.luau` | `projects/hidden-gems/Server/People.luau` | DIFF | 14519 | 17373 | -2854 | 169cf66e BUCK / Merge branch 'main' of https://github.com/ArslanTheGreat/mini-me into freebuff/eb10c5489d9257d11b5c1630; d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; +2 more |
| `ServerScriptService.BetaServer.PhysicalMining` | `projects/hidden-gems-beta/src/server/PhysicalMining.luau` | `projects/hidden-gems/Server/PhysicalMining.luau` | DIFF | 61641 | 57697 | +3944 | 98728450 BUCK / Pickaxe pass 18 round 16: PhysicalMining.strike sanitizes a non-finite Mine_HitWall clock (TEST ONLY); c05ae3df BUCK / Pickaxe pass 18 round 15: PhysicalMining.pickaxeInHand ignores a disabled or hidden pickaxe (TEST ONLY); 080082f7 BUCK / Pickaxe pass 17 round 17: PhysicalMining.strike resets an infinite seam Pick requirement to 1 (TEST ONLY; +9 more |
| `ServerScriptService.BetaServer.PickaxeOwn` | `projects/hidden-gems-beta/src/server/PickaxeOwn.luau` | `projects/hidden-gems/Server/PickaxeOwn.luau` | SAME | 715 | 715 | +0 |  |
| `ServerScriptService.BetaServer.PlaceLinks` | `projects/hidden-gems-beta/src/server/PlaceLinks.luau` | `projects/hidden-gems/Server/PlaceLinks.luau` | ONLY_IN_V794_REPO | 0 | 456 | -456 |  |
| `ServerScriptService.BetaServer.Ride` | `projects/hidden-gems-beta/src/server/Ride.luau` | `projects/hidden-gems/Server/Ride.luau` | ONLY_IN_V794_REPO | 0 | 16143 | -16143 |  |
| `ServerScriptService.BetaServer.RouteScan` | `projects/hidden-gems-beta/src/server/RouteScan.luau` | `projects/hidden-gems/Server/RouteScan.luau` | DIFF | 2852 | 2704 | +148 | 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.RusticFinish` | `projects/hidden-gems-beta/src/server/RusticFinish.luau` | `projects/hidden-gems/Server/RusticFinish.luau` | DIFF | 10815 | 10164 | +651 | 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.RusticForms` | `projects/hidden-gems-beta/src/server/RusticForms.luau` | `projects/hidden-gems/Server/RusticForms.luau` | DIFF | 15028 | 14184 | +844 | 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.RusticLook` | `projects/hidden-gems-beta/src/server/RusticLook.luau` | `projects/hidden-gems/Server/RusticLook.luau` | DIFF | 37345 | 36740 | +605 | d65c5a60 ArslanTheGreat / Lighting pass 2 round 8: Window glass palette 132,168,156 -> 112,142,132 (luma 0.63 -> 0.53) (; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.RusticShapes` | `projects/hidden-gems-beta/src/server/RusticShapes.luau` | `projects/hidden-gems/Server/RusticShapes.luau` | DIFF | 16360 | 16151 | +209 | 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.Save` | `projects/hidden-gems-beta/src/server/Save.luau` | `projects/hidden-gems/Server/Save.luau` | DIFF | 16090 | 11739 | +4351 |  |
| `ServerScriptService.BetaServer.SeamFloor` | `projects/hidden-gems-beta/src/server/SeamFloor.luau` | `projects/hidden-gems/Server/SeamFloor.luau` | DIFF | 3978 | 2747 | +1231 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 96286ff7 Buffy / Map floor and seam real faults: solid floors, non-colliding decoration, queryable patches and start-roc |
| `ServerScriptService.BetaServer.SeamRush` | `projects/hidden-gems-beta/src/server/SeamRush.luau` | `projects/hidden-gems/Server/SeamRush.luau` | DIFF | 24065 | 19045 | +5020 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; +2 more |
| `ServerScriptService.BetaServer.SeamWalk` | `projects/hidden-gems-beta/src/server/SeamWalk.luau` | `projects/hidden-gems/Server/SeamWalk.luau` | DIFF | 6252 | 5038 | +1214 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.ServerGuard` | `projects/hidden-gems-beta/src/server/ServerGuard.luau` | `projects/hidden-gems/Server/ServerGuard.luau` | DIFF | 20067 | 19056 | +1011 | b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.Shop` | `projects/hidden-gems-beta/src/server/Shop.luau` | `projects/hidden-gems/Server/Shop.luau` | SAME | 5684 | 5684 | +0 | b47da5f1 Dream-keeper / Round 14: phone UI fixes, GemkinPanel and GuidePanel source |
| `ServerScriptService.BetaServer.TestHarness` | `projects/hidden-gems-beta/src/server/TestHarness.luau` | `projects/hidden-gems/Server/TestHarness.luau` | SAME | 1635 | 1635 | +0 |  |
| `ServerScriptService.BetaServer.ToolOwn` | `projects/hidden-gems-beta/src/server/ToolOwn.luau` | `projects/hidden-gems/Server/ToolOwn.luau` | DIFF | 18327 | 17087 | +1240 | 7db5cd35 BUCK / Pickaxe pass 18 round 19: ToolOwn.equip refuses a non-number Health before the wait (TEST ONLY); 3f68c665 BUCK / Pickaxe pass 18 round 18: ToolOwn.handBack refuses invalid Health (TEST ONLY); 7e94b6ca BUCK / Pickaxe pass 18 round 17: ToolOwn.equip rechecks invalid Health after the wait (TEST ONLY); +4 more |
| `ServerScriptService.BetaServer.ToolUse` | `projects/hidden-gems-beta/src/server/ToolUse.luau` | `projects/hidden-gems/Server/ToolUse.luau` | DIFF | 7629 | 6652 | +977 | f802d5dc BUCK / Merge branch 'main' of https://github.com/ArslanTheGreat/mini-me into freebuff/079a0275b0144ba96f9a45ce; 10445416 BUCK / Pickaxe pass 17 round 08: ToolUse.onUse refuses a non-number or infinite Health body (TEST ONLY); 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; +1 more |
| `ServerScriptService.BetaServer.TownDresser` | `projects/hidden-gems-beta/src/server/TownDresser.luau` | `projects/hidden-gems/Server/TownDresser.luau` | DIFF | 1064 | 9741 | -8677 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.TownFolk` | `projects/hidden-gems-beta/src/server/TownFolk.luau` | `projects/hidden-gems/Server/TownFolk.luau` | DIFF | 9933 | 8460 | +1473 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.ToyPalette` | `projects/hidden-gems-beta/src/server/ToyPalette.luau` | `projects/hidden-gems/Server/ToyPalette.luau` | DIFF | 7466 | 7110 | +356 | 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `ServerScriptService.BetaServer.TravelDoors` | `projects/hidden-gems-beta/src/server/TravelDoors.luau` | `projects/hidden-gems/Server/TravelDoors.luau` | DIFF | 30845 | 29350 | +1495 | 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies); +1 more |
| `ServerScriptService.BetaServer.TreeDepth` | `projects/hidden-gems-beta/src/server/TreeDepth.luau` | `projects/hidden-gems/Server/TreeDepth.luau` | DIFF | 2154 | 2084 | +70 |  |
| `ServerScriptService.BetaServer.UltimateBoot` | `projects/hidden-gems-beta/src/server/UltimateBoot.luau` | `projects/hidden-gems/Server/UltimateBoot.luau` | DIFF | 1585 | 1462 | +123 |  |
| `ServerScriptService.BetaServer.VaultDress` | `projects/hidden-gems-beta/src/server/VaultDress.luau` | `projects/hidden-gems/Server/VaultDress.luau` | DIFF | 11252 | 10068 | +1184 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 51e3883f ArslanTheGreat / Merge remote-tracking branch 'origin/main'; +2 more |
| `ServerScriptService.BetaServer.VaultFix` | `projects/hidden-gems-beta/src/server/VaultFix.luau` | `projects/hidden-gems/Server/VaultFix.luau` | DIFF | 5197 | 4572 | +625 | 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; b8cedba6 Buffy / Map audit pass 16: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `ServerScriptService.BetaServer.VaultSurfaces` | `projects/hidden-gems-beta/src/server/VaultSurfaces.luau` | `projects/hidden-gems/Server/VaultSurfaces.luau` | DIFF | 4479 | 4434 | +45 |  |
| `ServerScriptService.BetaServer.VillageCavern` | `projects/hidden-gems-beta/src/server/VillageCavern.luau` | `projects/hidden-gems/Server/VillageCavern.luau` | DIFF | 69148 | 64512 | +4636 | e61c93d9 ArslanTheGreat / Lighting pass 2 round 6: Stair lantern light 1.3/26 -> 1.0/22 (seam glare) (TEST ONLY); 55183493 ArslanTheGreat / Merge origin/main into pass 17: keep pass 18 hasGround + walkway, boards/docs both sides; 196682db ArslanTheGreat / Map walk-around pass 17: 20 Studio Play rounds on fixed lighting, 3 map faults fixed in Play; +3 more |
| `ServerScriptService.BetaServer.Wallet` | `projects/hidden-gems-beta/src/server/Wallet.luau` | `projects/hidden-gems/Server/Wallet.luau` | DIFF | 4341 | 4271 | +70 | 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes |
| `ServerScriptService.BetaServer.WorldPaint` | `projects/hidden-gems-beta/src/server/WorldPaint.luau` | `projects/hidden-gems/Server/WorldPaint.luau` | DIFF | 14702 | 13877 | +825 | d65c5a60 ArslanTheGreat / Lighting pass 2 round 8: Window glass palette 132,168,156 -> 112,142,132 (luma 0.63 -> 0.53) (; 5849c8d0 ArslanTheGreat / Lighting pass 2 round 5: WorldPaint low walls get stoneLow (seam entry wall glare) (TEST ONLY); 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `ServerScriptService.BetaServer.ZoneLight` | `projects/hidden-gems-beta/src/server/ZoneLight.luau` | `projects/hidden-gems/Server/ZoneLight.luau` | DIFF | 4797 | 4038 | +759 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes |
| `ServerScriptService.GemGrowth` | `` | `` | PLACE_ONLY | 0 | 4998 | -4998 |  |
| `ServerScriptService.GemkinMine` | `` | `` | PLACE_ONLY | 0 | 13163 | -13163 |  |
| `ServerScriptService.HG_ClearBlockers` | `` | `` | PLACE_ONLY | 0 | 1655 | -1655 |  |
| `ServerScriptService.HG_OreDamage` | `` | `` | PLACE_ONLY | 0 | 3897 | -3897 |  |
| `ServerScriptService.HG_Warp` | `` | `` | PLACE_ONLY | 0 | 4461 | -4461 |  |
| `ServerScriptService.NeckGuard` | `` | `` | PLACE_ONLY | 0 | 1622 | -1622 |  |
| `ServerScriptService.OreArt` | `` | `` | PLACE_ONLY | 0 | 3240 | -3240 |  |
| `ServerScriptService.OreBreak` | `` | `` | PLACE_ONLY | 0 | 8395 | -8395 |  |
| `ServerScriptService.OreRevamp` | `` | `` | PLACE_ONLY | 0 | 18620 | -18620 |  |
| `ServerScriptService.OreStart` | `` | `` | PLACE_ONLY | 0 | 89 | -89 |  |
| `ServerScriptService.Outfitters` | `` | `` | PLACE_ONLY | 0 | 13586 | -13586 |  |
| `ServerScriptService.TravelDoors` | `` | `` | PLACE_ONLY | 0 | 14111 | -14111 |  |
| `ServerStorage.HG_Retired.AreaLight_retired_1797035801` | `` | `` | PLACE_ONLY | 0 | 7945 | -7945 |  |
| `ServerStorage.HG_Retired.AreaLight_retired_1797036138` | `` | `` | PLACE_ONLY | 0 | 8402 | -8402 |  |
| `ServerStorage.HG_Retired.CardArtIds_retired_1797044573` | `` | `` | PLACE_ONLY | 0 | 958 | -958 |  |
| `ServerStorage.HG_Retired.CardArtIds_retired_1797046941` | `` | `` | PLACE_ONLY | 0 | 954 | -954 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797037943` | `` | `` | PLACE_ONLY | 0 | 18627 | -18627 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797038450` | `` | `` | PLACE_ONLY | 0 | 20336 | -20336 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797038922` | `` | `` | PLACE_ONLY | 0 | 20558 | -20558 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797040989` | `` | `` | PLACE_ONLY | 0 | 20558 | -20558 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797043006` | `` | `` | PLACE_ONLY | 0 | 21244 | -21244 |  |
| `ServerStorage.HG_Retired.CardArt_retired_1797047294` | `` | `` | PLACE_ONLY | 0 | 21600 | -21600 |  |
| `ServerStorage.HG_Retired.Chibi_retired_1797030634` | `` | `` | PLACE_ONLY | 0 | 17603 | -17603 |  |
| `ServerStorage.HG_Retired.Chibi_retired_1797030998` | `` | `` | PLACE_ONLY | 0 | 18541 | -18541 |  |
| `ServerStorage.HG_Retired.Chibi_retired_1797035059` | `` | `` | PLACE_ONLY | 0 | 18715 | -18715 |  |
| `ServerStorage.HG_Retired.Config_retired_1797054393` | `` | `` | PLACE_ONLY | 0 | 8082 | -8082 |  |
| `ServerStorage.HG_Retired.DayCycle_retired_1797036137` | `` | `` | PLACE_ONLY | 0 | 9238 | -9238 |  |
| `ServerStorage.HG_Retired.DayCycle_retired_1797036567` | `` | `` | PLACE_ONLY | 0 | 9615 | -9615 |  |
| `ServerStorage.HG_Retired.DayCycle_retired_1797038451` | `` | `` | PLACE_ONLY | 0 | 9668 | -9668 |  |
| `ServerStorage.HG_Retired.DayCycle_retired_1797039271` | `` | `` | PLACE_ONLY | 0 | 11592 | -11592 |  |
| `ServerStorage.HG_Retired.DebugProbe_retired_1797033516` | `` | `` | PLACE_ONLY | 0 | 22026 | -22026 |  |
| `ServerStorage.HG_Retired.GirlCards_retired_1797040990` | `` | `` | PLACE_ONLY | 0 | 15724 | -15724 |  |
| `ServerStorage.HG_Retired.MineLifeClient_retired_1797030635` | `` | `` | PLACE_ONLY | 0 | 15836 | -15836 |  |
| `ServerStorage.HG_Retired.MineLifeClient_retired_1797033517` | `` | `` | PLACE_ONLY | 0 | 15836 | -15836 |  |
| `ServerStorage.HG_Retired.PickaxeOwn_retired_1797033518` | `` | `` | PLACE_ONLY | 0 | 4293 | -4293 |  |
| `ServerStorage.HG_Retired.Roster_retired_1797030390` | `` | `` | PLACE_ONLY | 0 | 22512 | -22512 |  |
| `ServerStorage.HG_Retired.Roster_retired_1797035802` | `` | `` | PLACE_ONLY | 0 | 22512 | -22512 |  |
| `ServerStorage.HG_Retired.RusticLook_retired_1797035800` | `` | `` | PLACE_ONLY | 0 | 35204 | -35204 |  |
| `ServerStorage.HG_Retired.ServerGuard_retired_1797042546` | `` | `` | PLACE_ONLY | 0 | 7000 | -7000 |  |
| `ServerStorage.HG_Retired.Tools_retired_1797035060` | `` | `` | PLACE_ONLY | 0 | 11069 | -11069 |  |
| `ServerStorage.HG_Retired.TravelDoors_retired_1797053283` | `` | `` | PLACE_ONLY | 0 | 12055 | -12055 |  |
| `ServerStorage.HG_Retired.TravelDoors_retired_1797054394` | `` | `` | PLACE_ONLY | 0 | 12473 | -12473 |  |
| `ServerStorage.HG_Retired.UndergroundLight_retired_1797038452` | `` | `` | PLACE_ONLY | 0 | 2711 | -2711 |  |
| `ServerStorage.HG_Retired.VillageCavern_retired_1797033522` | `` | `` | PLACE_ONLY | 0 | 45037 | -45037 |  |
| `ServerStorage.HG_Retired.VillageCavern_retired_1797052669` | `` | `` | PLACE_ONLY | 0 | 45267 | -45267 |  |
| `StarterPlayer.StarterCharacter.Animate` | `` | `` | PLACE_ONLY | 0 | 15630 | -15630 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.BagClient` | `projects/hidden-gems-beta/src/client/BagClient.luau` | `projects/hidden-gems/Client/BagClient.luau` | DIFF | 8609 | 8075 | +534 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.BetaClientLink` | `projects/hidden-gems-beta/src/client/BetaClientLink.luau` | `projects/hidden-gems/Client/BetaClientLink.luau` | DIFF | 5582 | 5258 | +324 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.Chibi` | `projects/hidden-gems-beta/src/client/Chibi.luau` | `projects/hidden-gems/Client/Chibi.luau` | ONLY_IN_V794_REPO | 0 | 13324 | -13324 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.CreatureIdle` | `projects/hidden-gems-beta/src/client/CreatureIdle.luau` | `projects/hidden-gems/Client/CreatureIdle.luau` | DIFF | 7011 | 5843 | +1168 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.DeepWellClient` | `projects/hidden-gems-beta/src/client/DeepWellClient.luau` | `projects/hidden-gems/Client/DeepWellClient.luau` | DIFF | 31031 | 30486 | +545 | 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes; 292ba78a Buffy / Round 14: finish source sync, board entry and lock release |
| `StarterPlayer.StarterPlayerScripts.BetaClient.FootDust` | `projects/hidden-gems-beta/src/client/FootDust.luau` | `projects/hidden-gems/Client/FootDust.luau` | SAME | 33619 | 33619 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); f1703cbc ArslanTheGreat / Movement audit pass 21 round 19: FootDust showCrater rejects non-finite landing normal, positi; +4 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.FootIK` | `projects/hidden-gems-beta/src/client/FootIK.luau` | `projects/hidden-gems/Client/FootIK.luau` | SAME | 10743 | 10743 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); e5fa298f Buffy / Movement audit pass 22 round 17: FootIK step sanitizes a non-finite stored fade weight before writing c; +2 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GaleWind` | `projects/hidden-gems-beta/src/client/GaleWind.luau` | `projects/hidden-gems/Client/GaleWind.luau` | SAME | 2249 | 2249 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 2d3a0c33 Buffy / Movement audit pass 22 round 18: GaleWind.play refuses an orphan character after the dead parent check ; afee3359 Buffy / Movement audit pass 18 round 07: GaleWind payload and Health guards (TEST ONLY) |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GearPanel` | `projects/hidden-gems-beta/src/client/GearPanel.luau` | `projects/hidden-gems/Client/GearPanel.luau` | DIFF | 14172 | 11939 | +2233 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GemkinPanel` | `projects/hidden-gems-beta/src/client/GemkinPanel.luau` | `projects/hidden-gems/Client/GemkinPanel.luau` | DIFF | 10419 | 9779 | +640 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes; +1 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCardsClient` | `projects/hidden-gems-beta/src/client/GirlCardsClient.luau` | `projects/hidden-gems/Client/GirlCardsClient.luau` | DIFF | 23319 | 21757 | +1562 | 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCompanions` | `projects/hidden-gems-beta/src/client/GirlCompanions.luau` | `projects/hidden-gems/Client/GirlCompanions.luau` | DIFF | 6996 | 6153 | +843 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 3d663274 Buffy / Map audit pass 18: 20 fresh TEST ONLY rounds with 43 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GuidanceHud` | `projects/hidden-gems-beta/src/client/GuidanceHud.luau` | `projects/hidden-gems/Client/GuidanceHud.luau` | SAME | 18240 | 18240 | +0 | 292ba78a Buffy / Round 14: finish source sync, board entry and lock release |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GuidePanel` | `projects/hidden-gems-beta/src/client/GuidePanel.luau` | `projects/hidden-gems/Client/GuidePanel.luau` | DIFF | 14571 | 13767 | +804 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 5bf47f1f Buffy / Map audit pass 19: 20 fresh TEST ONLY rounds with 35 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HGFootIK` | `projects/hidden-gems-beta/src/client/HGFootIK.luau` | `projects/hidden-gems/Client/HGFootIK.luau` | SAME | 548 | 548 | +0 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HUD` | `projects/hidden-gems-beta/src/client/HUD.luau` | `projects/hidden-gems/Client/HUD.luau` | ONLY_IN_V794_REPO | 0 | 663 | -663 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons` | `projects/hidden-gems-beta/src/client/HudButtons.luau` | `projects/hidden-gems/Client/HudButtons.luau` | SAME | 28837 | 28837 | +0 | 292ba78a Buffy / Round 14: finish source sync, board entry and lock release |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HudClient` | `projects/hidden-gems-beta/src/client/HudClient.luau` | `projects/hidden-gems/Client/HudClient.luau` | DIFF | 6852 | 6703 | +149 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HudNotices` | `projects/hidden-gems-beta/src/client/HudNotices.luau` | `projects/hidden-gems/Client/HudNotices.luau` | ONLY_IN_V794_REPO | 0 | 5463 | -5463 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.Loadout` | `projects/hidden-gems-beta/src/client/Loadout.luau` | `projects/hidden-gems/Client/Loadout.luau` | ONLY_IN_V794_REPO | 0 | 1092 | -1092 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.Locomotion` | `projects/hidden-gems-beta/src/client/Locomotion.luau` | `projects/hidden-gems/Client/Locomotion.luau` | SAME | 5206 | 5206 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 08b94986 Buffy / Movement audit pass 22 close-out: lean into turns restored, 20 rounds, docs and spec closed (TEST ONLY); b8113963 Buffy / Movement audit pass 22 round 19: Locomotion Heartbeat ignores NaN and infinite WalkSpeed so report does; +5 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.MineLifeClient` | `projects/hidden-gems-beta/src/client/MineLifeClient.luau` | `projects/hidden-gems/Client/MineLifeClient.luau` | DIFF | 38674 | 33771 | +4903 | 9e8e426e BUCK / Pickaxe pass 18 round 07: MineLifeClient.reachNow rejects an infinite Reach (TEST ONLY); 5491ca59 BUCK / Pickaxe pass 17 round 11: MineLifeClient.startStrike normalizes a non-number or infinite swing length (T; 550547e1 BUCK / Pickaxe pass 17 round 10: MineLifeClient.swing bare-hand refusal clears the click cooldown (TEST ONLY); +21 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.MoveFeel` | `projects/hidden-gems-beta/src/client/MoveFeel.luau` | `projects/hidden-gems/Client/MoveFeel.luau` | SAME | 7277 | 7277 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); f18ef4a9 Buffy / Movement audit pass 22 round 05: MoveFeel camera roll resets on clear, death, seat and non-local player; +5 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.MovePoseRunner` | `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` | `projects/hidden-gems/Client/MovePoseRunner.luau` | SAME | 40744 | 40744 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); 90799819 Buffy / Movement audit pass 22 round 08: MovePoseRunner step lift and feel side normalize huge finite move vect; +13 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.MoveR6Layer` | `projects/hidden-gems-beta/src/client/MoveR6Layer.luau` | `` | ONLY_IN_V794_REPO | 0 | 59335 | -59335 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.MoveStride` | `projects/hidden-gems-beta/src/client/MoveStride.luau` | `projects/hidden-gems/Client/MoveStride.luau` | SAME | 14563 | 14563 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 00e05fe0 Buffy / Movement audit pass 22 round 14: MoveStride.publish guards non-finite phase, separation, cadence and sp; 373fc366 Buffy / Movement audit pass 22 round 13: MoveStride.capture checks hip C1 and RootJoint C0 and C1 finite (TEST ; +6 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PhotoHelper` | `projects/hidden-gems-beta/src/client/PhotoHelper.luau` | `projects/hidden-gems/Client/PhotoHelper.luau` | DIFF | 5177 | 4673 | +504 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PhotoModeClient` | `projects/hidden-gems-beta/src/client/PhotoModeClient.luau` | `projects/hidden-gems/Client/PhotoModeClient.luau` | DIFF | 3260 | 2893 | +367 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeClient` | `projects/hidden-gems-beta/src/client/PickaxeClient.luau` | `projects/hidden-gems/Client/PickaxeClient.luau` | DIFF | 16482 | 10852 | +5630 | bdfd0cd3 BUCK / Pickaxe pass 18 round 02: PickaxeClient.bindTool rejects a non-finite Handle transparency in Equipped an; 266e3527 BUCK / Pickaxe pass 17 round 04: PickaxeClient.bindTool Equipped hook skips a disabled pickaxe (TEST ONLY); c01b4ed4 BUCK / Pickaxe pass 17 round 03: PickaxeClient.tierNow rejects an infinite BETA_Pick (TEST ONLY); +13 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient` | `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` | `projects/hidden-gems/Client/PickaxeJuiceClient.luau` | DIFF | 30230 | 28677 | +1553 | 4bd0e180 BUCK / Pickaxe pass 18 round 20: PickaxeJuiceClient.shake stops on a non-number Health body (TEST ONLY); 13188e27 BUCK / Pickaxe pass 17 round 20: PickaxeJuiceClient.onCorePop ignores a NaN or infinite drop point (TEST ONLY); 6cb3e65b BUCK / Pickaxe pass 17 round 19: PickaxeJuiceClient.shake stops on an infinite Health body (TEST ONLY); +4 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PlayerMoves` | `projects/hidden-gems-beta/src/client/PlayerMoves.luau` | `projects/hidden-gems/Client/PlayerMoves.luau` | SAME | 32306 | 32306 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); d3e5ec25 Buffy / Movement audit pass 22 round 20: PlayerMoves CharacterAdded clears parkour, slide, roll, dash, wall run; +21 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.QualityClient` | `projects/hidden-gems-beta/src/client/QualityClient.luau` | `projects/hidden-gems/Client/QualityClient.luau` | DIFF | 8107 | 7375 | +732 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.RadiantRing` | `projects/hidden-gems-beta/src/client/RadiantRing.luau` | `projects/hidden-gems/Client/RadiantRing.luau` | DIFF | 4960 | 4870 | +90 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.RideClient` | `projects/hidden-gems-beta/src/client/RideClient.luau` | `projects/hidden-gems/Client/RideClient.luau` | ONLY_IN_V794_REPO | 0 | 3960 | -3960 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.RushHud` | `projects/hidden-gems-beta/src/client/RushHud.luau` | `projects/hidden-gems/Client/RushHud.luau` | DIFF | 8395 | 6866 | +1529 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes; ce68fc4f ArslanTheGreat / Map walk-around pass 16: quest accept notice, RushHud layout, Play frames and report; +1 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar` | `projects/hidden-gems-beta/src/client/SprintBar.luau` | `projects/hidden-gems/Client/SprintBar.luau` | DIFF | 4925 | 4725 | +200 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind` | `projects/hidden-gems-beta/src/client/SprintWind.luau` | `projects/hidden-gems/Client/SprintWind.luau` | SAME | 15968 | 15968 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 3691f348 ArslanTheGreat / Movement audit pass 20 round 19: SprintWind stops wind on infinite Health (TEST ONLY); deb33725 Buffy / Movement audit pass 18 round 15: SprintWind Died connection cleanup (TEST ONLY); +3 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.StancePoseRunner` | `projects/hidden-gems-beta/src/client/StancePoseRunner.luau` | `projects/hidden-gems/Client/StancePoseRunner.luau` | SAME | 7349 | 7349 | +0 | 6b0df42f ArslanTheGreat / Make v794 movement the repo baseline; supersede passes 17-23 movement files; 33ce7e7f Buffy / Movement audit pass 23: 20 fresh movement guards and stale pin sync (TEST ONLY); 844297dc Buffy / Movement audit pass 22 round 15: StancePoseRunner.applyPose writes target HipHeight when live value is ; +5 more |
| `StarterPlayer.StarterPlayerScripts.BetaClient.TalkBox` | `projects/hidden-gems-beta/src/client/TalkBox.luau` | `projects/hidden-gems/Client/TalkBox.luau` | DIFF | 11204 | 9247 | +1957 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY; 45d6f17a Buffy / Map audit pass 17: 20 fresh TEST ONLY rounds with 60 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.ToolInput` | `projects/hidden-gems-beta/src/client/ToolInput.luau` | `projects/hidden-gems/Client/ToolInput.luau` | DIFF | 9306 | 9306 | +0 | 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `StarterPlayer.StarterPlayerScripts.BetaClient.TravelDoorsClient` | `projects/hidden-gems-beta/src/client/TravelDoorsClient.luau` | `projects/hidden-gems/Client/TravelDoorsClient.luau` | DIFF | 7321 | 6816 | +505 | d5e875d9 BUCK / Map audit pass 20: 20 fresh TEST ONLY rounds with 41 tests and fixes |
| `StarterPlayer.StarterPlayerScripts.BetaClient.TreeDepthClient` | `projects/hidden-gems-beta/src/client/TreeDepthClient.luau` | `projects/hidden-gems/Client/TreeDepthClient.luau` | DIFF | 8165 | 7794 | +371 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateBar` | `projects/hidden-gems-beta/src/client/UltimateBar.luau` | `projects/hidden-gems/Client/UltimateBar.luau` | DIFF | 6004 | 5371 | +633 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateCinema` | `projects/hidden-gems-beta/src/client/UltimateCinema.luau` | `projects/hidden-gems/Client/UltimateCinema.luau` | DIFF | 6220 | 5251 | +969 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.UndergroundLight` | `projects/hidden-gems-beta/src/client/UndergroundLight.luau` | `projects/hidden-gems/Client/UndergroundLight.luau` | DIFF | 9300 | 7945 | +1355 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.VerdantRoots` | `projects/hidden-gems-beta/src/client/VerdantRoots.luau` | `projects/hidden-gems/Client/VerdantRoots.luau` | DIFF | 6066 | 5907 | +159 | 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `StarterPlayer.StarterPlayerScripts.BetaClient.VillageReveal` | `projects/hidden-gems-beta/src/client/VillageReveal.luau` | `projects/hidden-gems/Client/VillageReveal.luau` | DIFF | 9500 | 8585 | +915 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.VillageSnipeHud` | `projects/hidden-gems-beta/src/client/VillageSnipeHud.luau` | `projects/hidden-gems/Client/VillageSnipeHud.luau` | DIFF | 21232 | 21145 | +87 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.WalletHud` | `projects/hidden-gems-beta/src/client/WalletHud.luau` | `projects/hidden-gems/Client/WalletHud.luau` | SAME | 3322 | 3322 | +0 |  |
| `StarterPlayer.StarterPlayerScripts.BetaClient.WorldMotion` | `projects/hidden-gems-beta/src/client/WorldMotion.luau` | `projects/hidden-gems/Client/WorldMotion.luau` | DIFF | 20625 | 20190 | +435 | 4215a6fc ArslanTheGreat / Lighting pass 2 round 12: WorldMotion white anchors and bright mist/smoke colours muted (TEST ; 3dde33f5 ArslanTheGreat / Light mood pass: tone down bright whites and lights in the map areas (BETA + map copies) |
| `StarterPlayer.StarterPlayerScripts.BetaClient.WorldMotionClient` | `projects/hidden-gems-beta/src/client/WorldMotionClient.luau` | `projects/hidden-gems/Client/WorldMotionClient.luau` | DIFF | 10996 | 9324 | +1672 | b12bcfc7 ArslanTheGreat / NPC pass 1: stock R6 rebuild, classic clothing, de-bunched town and clean talk flow (TEST ONLY |
| `StarterPlayer.StarterPlayerScripts.FieldBag` | `projects/hidden-gems-beta/src/starter/FieldBag.luau` | `projects/hidden-gems/Client/Top/FieldBag.luau` | SAME | 14513 | 14513 | +0 | 292ba78a Buffy / Round 14: finish source sync, board entry and lock release |
| `StarterPlayer.StarterPlayerScripts.OreTeamInput` | `` | `` | PLACE_ONLY | 0 | 1255 | -1255 |  |
| `StarterPlayer.StarterPlayerScripts.TravelDoorsClient` | `` | `` | PLACE_ONLY | 0 | 2245 | -2245 |  |
| `Workspace.Cabins.StarterCabin.Chest_Lantern.Reward.Lantern.Configurations` | `` | `` | PLACE_ONLY | 0 | 199 | -199 |  |
| `Workspace.Cabins.StarterCabin.Chest_Lantern.Reward.Lantern.Script` | `` | `` | PLACE_ONLY | 0 | 1281 | -1281 |  |
| `Workspace.Cabins.StarterCabin.Chest_Lantern.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Cabins.StarterCabin.Chest_Lantern.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Acceleration_Coil.Reward.Acceleration Coil.Script` | `` | `` | PLACE_ONLY | 0 | 1451 | -1451 |  |
| `Workspace.Tools.Chest_Acceleration_Coil.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Acceleration_Coil.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Cyclotron.Reward.Cyclotron.LocalScript` | `` | `` | PLACE_ONLY | 0 | 2367 | -2367 |  |
| `Workspace.Tools.Chest_Cyclotron.Reward.Cyclotron.Script` | `` | `` | PLACE_ONLY | 0 | 146 | -146 |  |
| `Workspace.Tools.Chest_Cyclotron.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Cyclotron.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.GlowScript` | `` | `` | PLACE_ONLY | 0 | 1447 | -1447 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.MoveScript` | `` | `` | PLACE_ONLY | 0 | 338 | -338 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.FireFly.RemoveScript` | `` | `` | PLACE_ONLY | 0 | 367 | -367 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.InitSpawnScript` | `` | `` | PLACE_ONLY | 0 | 495 | -495 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.ReadMe` | `` | `` | PLACE_ONLY | 0 | 770 | -770 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.FireFlySwarm.SpawnScript` | `` | `` | PLACE_ONLY | 0 | 430 | -430 |  |
| `Workspace.Tools.Chest_Firefly.Reward.Firefly Jar.Script` | `` | `` | PLACE_ONLY | 0 | 673 | -673 |  |
| `Workspace.Tools.Chest_Firefly.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Firefly.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Gravity_Coil.Reward.GravityCoil.Script` | `` | `` | PLACE_ONLY | 0 | 2877 | -2877 |  |
| `Workspace.Tools.Chest_Gravity_Coil.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Gravity_Coil.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Invisibility_Cloak.Reward.InvisibilityCloak.Script` | `` | `` | PLACE_ONLY | 0 | 1755 | -1755 |  |
| `Workspace.Tools.Chest_Invisibility_Cloak.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Invisibility_Cloak.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |
| `Workspace.Tools.Chest_Teleport.Reward.Teleport.LocalScript` | `` | `` | PLACE_ONLY | 0 | 1432 | -1432 |  |
| `Workspace.Tools.Chest_Teleport.Reward.Teleport.Script` | `` | `` | PLACE_ONLY | 0 | 173 | -173 |  |
| `Workspace.Tools.Chest_Teleport.Script` | `` | `` | PLACE_ONLY | 0 | 3212 | -3212 |  |
| `Workspace.Tools.Chest_Teleport.Script.ChestLocalScript` | `` | `` | PLACE_ONLY | 0 | 400 | -400 |  |

## Recommendation

Master ordered the complete v794 restore, so all 148 BETA src scripts present in v794 are restored to v794 and
the 3 post-v794 scripts were removed from BETA src. HL/LM-specific map copies and Boofy place-only files stay
untouched. Keep v794 for every restored file; old commits remain in GitHub history.
