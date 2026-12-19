# Hollow Lanterns and Lost Meridian code parity with BETA

Date: 2026-12-17. Scope: repo source only, against current `origin/main`.

> 2026-12-19 update: the counts and file differences below are the 2026-12-17 baseline.
> See `2026-12-19 audit parity port` at the end for the current pass and remaining differences. No Roblox Studio place
was opened, edited, played, saved or published; `SAVE-LOCK.md`, `BOARD-BUFFY.md` and every BETA source
file are untouched.

## Where the map source lives

The repo had BETA source under `projects/hidden-gems-beta/src` and no HL/LM source tree (the old
`projects/hidden-gems/src` is the earlier Glasswater project and was left alone). The map source tree is
now under `projects/hidden-gems/`:

| repo folder | live place path | files |
|---|---|---:|
| `projects/hidden-gems/Shared` | `ReplicatedStorage.Shared` | 44 |
| `projects/hidden-gems/Server` | `ServerScriptService.BetaServer` | 69 |
| `projects/hidden-gems/Server/Top` | `ServerScriptService` top-level scripts | 16 |
| `projects/hidden-gems/Client` | `StarterPlayerScripts.BetaClient` | 51 |
| `projects/hidden-gems/Client/Top` | `StarterPlayerScripts` top-level helpers | 4 |

One runtime-selected tree serves both maps: `ReplicatedStorage.HG_Beta_PlaceInfo.MapKey`
(`HollowLanterns` or `LostMeridian`) selects the map, with `game.PlaceId` as the fallback. The three place
ids are kept: Wellmouth `102583151469622`, Hollow Lanterns `107283362385679`, Lost Meridian `86033568702773`.

## File-by-file comparison

Current `origin/main` BETA source has 145 `.luau` files: 39 shared, 62 server, 43 client and
`starter/FieldBag.luau`. All 145 have a map copy. 131 are byte-identical (line endings normalised) and at
parity; 14 intentionally differ:

| layer | BETA file | map reason | map location |
|---|---|---|---|
| Shared | `Config.luau` | place-keyed save keys, `mapName`, `oreMap`, HL `mapOre` | `Shared/Config.luau:12-37, 214, 251, 494-496` |
| Shared | `Roster.luau` | keeps 56 girls, six map-exclusive girls, live mining table as `miningById`, `ABILITY_PLAN`, `tierSize` and `mapOf` | `Shared/Roster.luau:151-161, 254-259, 283-520, 522-532, 574-578, 629` |
| Shared | `GemkinData.luau` | keeps `MAP_GIRLS` / `mapOf` for both maps | `Shared/GemkinData.luau:113-125` |
| Shared | `Tools.luau` | keeps the Miner's Chalk tool added in the map places | `Shared/Tools.luau:22, 49, 60-75` |
| Shared | `CaveLight.luau` | adds LM rooms to `CaveLight.measure`; BETA source already has the HL `HollowRings` branch | `Shared/CaveLight.luau:199-213, 245-255` |
| Server | `VillageCavern.luau` | skips the BETA village build in map places and starts only Guidance/TravelDoors (+ LM Deep Well) | `Server/VillageCavern.luau:924-950` |
| Server | `HoleGrid.luau` | skips the BETA hole grid in map places | `Server/HoleGrid.luau:45-48` |
| Server | `SeamFloor.luau` | skips the BETA seam floor in map places | `Server/SeamFloor.luau:46-48` |
| Server | `FallRig.luau` | skips the BETA fall rig in map places | `Server/FallRig.luau:66-68` |
| Server | `GirlCards.luau` | skips BETA find plinths in map places | `Server/GirlCards.luau:490-498` |
| Server | `ServerGuard.luau` | accepts either map's own `SpawnLocation`; deep dead line `-320` for HL/LM | `Server/ServerGuard.luau:55, 424` |
| Server | `FallSave.luau` | adds LM safe spots; keeps BETA HL spots, safe-ground rescue and teleport/gate forget guard | `Server/FallSave.luau:34-35, 56-120, 165` |
| Server | `Guidance.luau` | map spawn/dark/well spots, LM wording, `HG_Ores` node lookup | `Server/Guidance.luau:103-120, 410, 429-452` |
| Client | `UndergroundLight.luau` | restores the surface atmosphere after a cave fade | `Client/UndergroundLight.luau:113-115, 181-183` |

The other 131 files are already at parity with current BETA source, including:
- `Client/WorldMotionClient.luau:112,135` has the `underHumanoidRig` guard and is identical to BETA.
- `Client/PickaxeClient.luau:156,251` has the stale `BETA_Pick` / toast re-check fix and pickaxe pass 4/5/6
  changes, and is identical to BETA.
- `Server/TravelDoors.luau:44-69, 511-517` carries all three door layouts and the arrival placement fix.
- `Client/Top/FieldBag.luau` is identical to the new BETA `starter/FieldBag.luau` (wallet and glimmer cost).
- `Server/FallSave.luau` ports the latest BETA pass 10 `nearestSafeGround` fix (`:56,99,103,118,120`).

## Ported mechanics and fixes (in order)

**Critical bugs**
- `WorldMotionClient` guard: copied BETA source (`Client/WorldMotionClient.luau:112,135`), so welded
  tool parts are never written as townsperson heads in HL or LM.
- `PickaxeClient`: copied BETA source (`Client/PickaxeClient.luau:156,251`), so the old welded `BETA_Pick`
  does not pin the rig or flash a false "No pickaxe equipped".
- `ServerGuard`: both map places accept their own SpawnLocation (`Server/ServerGuard.luau:55`) and use the
  `-320` dead line in deep caves (`:424`), so LM's spawn and both maps' deep halls work.
- BETA-only boot builders are guarded off in map places: `VillageCavern` (`:929`), `HoleGrid` (`:45`),
  `SeamFloor` (`:46`), `FallRig` (`:66`) and `GirlCards` (`:490`) do not build BETA town geometry in a map.
- `GateLinks` does not wait forever for the missing `HG_Town_G0` in a map place (`Server/GateLinks.luau:8`).
- `FallSave` uses the checked safe ground fix from BETA map pass 10/11 (`Server/FallSave.luau:56-120`) and
  keeps LM's tide vault / sunken shrine spots (`:34-35`) and the teleport/gate forget guard (`:165`).

**Gameplay and navigation**
- Map places keep their own spawn, dark spot and Deep Well spots in `Guidance` (`:103-120`), LM quest
  wording (`:112-123`), `HG_Ores` seam lookup (`:410`) and map fallbacks (`:429-452`); BETA keeps its own.
- `VillageCavern` starts `Guidance` and `TravelDoors` in map places and starts `DeepWell` at
  `(-22, -30.1, -171)` on LM (`:943`), without running BETA village passes.
- `Roster` keeps the map-exclusive six and all 56 girls with live mining data:
  `g.mining = miningById[g.id]` (`:577`), `ABILITY_PLAN` (`:629`), `g.map` (`:578`) and `chibiSize`
  (`:574`). The live map `GemkinMine` reads the `stats` table shape provided by `miningById`; latest BETA's
  `MINING` table carries the same per-girl data in flat form.
- `GemkinData` keeps the six map girls and `mapOf` (`:113-125`); `GemkinPools` keeps both maps' rows,
  map girl table and HL PASS 305 empty-window rows.
- `PickaxeClient`, `PickaxeJuiceClient`, `MineLife`, `MineLifeClient`, `PhysicalMining`, `ToolOwn`,
  `ToolUse`, `PickaxeSwing`, `PickaxeHit`, `MovePose`, `MovePoseRunner` and the other 31 BETA files changed
  in pickaxe passes 4-7, map passes 9-11 and movement pass 10 carry those changes directly, since they are byte-identical
  copies of current BETA source.
- `CaveLight` measures LM rooms (`:199-213`) and keeps the BETA HL `HollowRings` branch (`:245-255`).
- `TravelDoors` is a byte-identical BETA copy and already places arrivals in front of the doors.
- `FieldBag` is updated to BETA `starter/FieldBag.luau` (`Client/Top/FieldBag.luau`), giving HL/LM the live
  wallet attribute and glimmer cost display.

**Visual quality and atmosphere**
- `UndergroundLight` restores the surface atmosphere density, haze and colour after a cave fade
  (`:113-115, 181-183`), so HL/LM no longer stay in cave fog above ground.
- `CaveLight` map rooms (`:199-213`) keep LM's vault, mine and deep hall measured in the map's own bounds.
- `FallSave` and `Guidance` use the map's coordinates, so rescue and quest markers point at real map spots.

**Performance and polish**
- BETA boot builders skipped in map places mean no wasted BETA town/hole/seam/fall/plinth builds on HL or LM.
- Config reads `MapKey` once and falls back to `PlaceId`; save store name and key prefix stay
  `HiddenGemsHL`/`hl_profile_` and `HiddenGemsLM`/`lm_profile_` (`Shared/Config.luau:12-37, 214`).
- HL gets `Config.mapName` and `Config.mapOre = { oreType = 'MapGem', tier = 'stone' }` (`:494-496`).
- `Tools` keeps the Miner's Chalk tool (`:22, 49, 61-75`).

## Map-only files kept (not in BETA source)

- Shared: `GemkinGuidebook`, `GemkinPools`, `HGDebug`, `HG_WriteProbe`, `MapOre`.
- Server: `Boot`, `GateLinks`, `Guide`, `Inventory`, `ItemVisuals`, `PlaceLinks`, `Ride`; top-level
  `GemGrowth`, `GemkinMine`, `HG_BetaServerStart`, `HG_ClearBlockers`, `HG_DeepGate`, `HG_Hollow_Sway`,
  `HG_OreDamage`, `HG_ReturnToTown`, `HG_TravelDoors`, `HG_Warp`, `NeckGuard`, `OreArt`, `OreBreak`,
  `OreRevamp`, `OreStart`, `Outfitters`.
- Client: `Chibi`, `GemkinPanel`, `GuidePanel`, `HGReadout`, `HUD`, `HudNotices`, `Loadout`, `RideClient`;
  top-level `OreTeamInput`, `TravelDoorsClient`, `HG_TravelDoorsClient` (`FieldBag` is now the BETA copy).

## Skipped BETA-map-only items and why

- BETA town/village geometry and passes in `VillageCavern`, `HoleGrid`, `SeamFloor`, `FallRig` and
  `GirlCards` find plinths: HL/LM have their own layouts and no `HG_Town_G0`; the runtime `MapKey` guards
  skip the build and keep only the shared start-up modules.
- BETA prop and cast positions, BETA map layout and BETA town spots in `Guidance`/`CaveLight`/`FallSave`:
  BETA keeps its own values when `MapKey` is absent; HL/LM use their own spots and bounds.
- BETA `src/world/StarterCharacter.rbxmx`: a rig/place asset, not a Luau script; HL/LM keep their live rig.
- BETA-only pools/cast not used in map places are not duplicated; the shared pools file keeps both map rows
  and BETA rows, and the runtime map filter stays in `Roster`/`GemkinData`/`GemkinPools`.

## Tests run

- `python3 -m unittest scripts.test.test_hl_lm_parity -v`: 7 tests, all OK on the final rebased map tree (parity of all
  145 BETA files, map-only files, save keys/place ids, exclusive girls, map guards, underHumanoid guard,
  latest FallSave fix and starter FieldBag).
- `luau-analyze.exe` over all 184 map `.luau` files: 0 `SyntaxError` diagnostics (type noise only because
  Roblox globals are absent in the standalone CLI).
- `python3 scripts/maintain.py --write --ack-source --tests 2804`: count mirrors updated, source and content
  digests acknowledged for the new map tree/progress entry, docs and local links consistent.
- `python3 scripts/maintain.py --check --tests 2804`: PASS (progress feed, docs and local links).
- Count mirror tests: `test_feed_mirrors_the_real_suite` and `test_readme_mirrors_the_real_suite` PASS after
  the 2804 mirror update.
- Full repo suite on the previous rebased tree (`a676bbe4`, 2422 tests): `Ran 2422 tests in 536.731s` -
  failures=15, errors=4, skipped=265. All 7 new map parity tests passed and both count mirror tests passed
  after the mirror update. The 19 failures/errors were outside the map tree: Windows CLI path failures in
  backend/research/overnight tests (6), Windows path separator/checksum tests (4: day_page, props, scenery,
  v59 mesh manifest), live Studio MCP detection tests (2: multi_studio, pipeline - three Studio windows are
  connected), the known every-push-posts history checks (3), and four upstream failures already on
  origin/main from the latest BETA commits (deploy walker 145 vs 144 for the new starter FieldBag,
  bare-hands-mine place contract, OreRevamp project tree lookup, FieldBag place-only shadow). After the
  final rebase onto current `origin/main` (current origin/main tests before this change), the 7 map parity
  tests, Luau parse, maintain and count mirror checks were rerun on the refreshed map tree; the full suite
  was not rerun after that rebase.

## Still needs Studio sync or a Play check

- Sync the map source tree into the Hollow Lanterns (`107283362385679`) and Lost Meridian (`86033568702773`)
  Studio places (separate Studio-window step; no Studio window was opened or edited here).
- Play-check in each map: WorldMotionClient welded-tool guard, PickaxeClient swing/toast with the latest
  pickaxe pass 4 changes, FieldBag wallet/glimmer display, FallSave safe-ground rescue, Guidance spots and
  LM wording, CaveLight LM room fade, UndergroundLight surface restore, TravelDoors arrival placement and
  the map-exclusive girls in GemkinMine/Roster.
- HL/LM live places have not been updated by this task, and no publish was made.
## 2026-12-19 audit parity port (BETA rounds 19-20, Lost Meridian rounds 17-18)

Repo source only, against `origin/main` `ead809ae6`. No Studio place was opened, saved, edited or
published; `SAVE-LOCK.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and the live map places were untouched.

Ported:
- BETA to the map tree: `Client/VillageSnipeHud.luau` (ROMAN I-VIII, clamp 1-8, NEXT header fix and
  per-frame text cache; the map copy is now byte-identical to BETA), `Server/DeepWell.luau`
  (`addDust` captures `Wallet.add` ok/added and the new Shards balance in both branches),
  `Client/HudButtons.luau` (`CardArtIds` picture fallback, 36x36 row art and 268x128 profile banner),
  `Client/MineLifeClient.luau` (desktop HealthBar lifts clear of QuestPanel at 991x452; 319x547 phone
  stays clean), and `Client/GuidanceHud.luau` (per-frame label writes only when text changes).
- Lost Meridian to BETA and the map tree: `Client/HudButtons.luau` (1 copy / N copies wording, GEMS panel
  height clamp so CLOSE fully shows, and 46 px empty rows with a 48 px step), plus the per-frame text
  caches in `Client/GuidanceHud.luau` and `Client/VillageSnipeHud.luau`.
- Not applicable in repo source: the dead Bank `Deposit` and Tavern `Order` `ProximityPrompt.Enabled = false`
  fix. Those prompts are saved place instances (`Workspace.HG_Town_G0.HG_Town_G6_Interiors.BankCounter.ProximityPrompt`
  and `...TavernBar.ProximityPrompt`) and no `.luau` creates or references them, so the fix is a Studio sync
  step, not a source edit.

Current file comparison after this pass: BETA source has 40 shared, 64 server and 46 client `.luau` files
(plus `starter/FieldBag.luau`); the map tree has 43 shared, 71 server and 52 client `.luau` files
(plus its Top scripts). 129 copied files are identical; 21 copied files still differ:

- Shared (5): `CaveLight` (map cave bounds/room measurement and guards), `Config` (place-keyed ids and save
  stores), `GemkinData` (`MAP_GIRLS`/`mapOf`), `HudLayout` (map lacks BETA `guidePanel` and Round 15-16
  layout additions), `Roster` (six map-exclusive girls, `miningById`, `ABILITY_PLAN`, `tierSize`, map areas).
- Server (12): `BlockyBody`, `CreatureShells`, `CreatureSkin`, `FindTruth`, `Shop` (map copy keeps its own
  argument/instance guards and shop rules), `FallRig`, `HoleGrid`, `SeamFloor`, `ServerGuard`,
  `VillageCavern` (map guards skip BETA town builders; own spawn/dead line), `FallSave` (map safe spots and
  rescue), `Guidance` (map spots, LM wording, `HG_Ores` lookup).
- Client (4): `GuidanceHud` (map fixed layout without `HudLayout.guidePanel`/EdgeMenu hiding; fix 9 is in
  both), `HudButtons` (BETA EdgeMenu integration, BaseW/BaseH attributes and viewport resize listener; map
  simpler `closeAll`/`refresh`, extra "and N more Gemkin" row and profile fallbacks; fixes 4, 6, 7 and 8 are
  in both), `UndergroundLight` (map cave sync/surface restore), `WalletHud` (map three-chip wallet HUD).

Map-only files remain as listed above. The live Hollow Lanterns (`107283362385679`) and Lost Meridian
(`86033568702773`) places still need a Studio sync later; this pass changed repo source only.
