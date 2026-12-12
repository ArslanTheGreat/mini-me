# Hollow Lanterns W02 and Lost Meridian W03 — read-only inventory

Measured on 2026-12-12 from the two Studio windows on the bridge, with `execute_luau` read-only calls in the
Server data model. No value was written, saved or published. Nothing in this file is a guess: each number is a
count or a property read from the open place.

| | Hollow Lanterns W02 | Lost Meridian W03 |
|---|---|---|
| Place id | 88551879661322 | 91217345840369 |
| Universe id | 10784121289 | 10784123856 |
| BaseParts in Workspace | 665 | 1099 |
| Unanchored parts | 22 (17 = the leftover character, 5 = welded lantern parts) | 17 (the leftover character) |
| Lowest part y / `FallenPartsDestroyHeight` | −240.5 / −500 | −333 / −500 |
| Parts below y −400 | 0 | 0 |
| Lights | 188 | 69 |
| ProximityPrompts / ClickDetectors | 1 / 0 | 1 / 0 |
| StarterPack tools, Teams, StarterGui | none, 0, empty | none, 0, empty |

Both places belong to **different universes** from each other and from BETA (102583151469622, universe 10783977372).
Roblox only teleports inside one universe; see `docs/ROBLOX-PLACE-LINKING.md`.

## 1. Workspace, top level

### W02 — Hollow Lanterns

| Top-level node | Parts | What the name and contents say it is |
|---|---|---|
| `HG_Hollow_Deep` | 438 | The playable cavern route. Terrace 144, SpiralStep 64, GlowCaps 28, LampRock 24, Landing 24, RampLip 24, RootClump 21, TerraceLamp 18, Ramp 12, VolumeAnchor 12, WallLamp 12, IceShard 7, FungusStem 6, GillDisc 6, RootPillar 6, ShroomGlow 6, SpiralGuard 6, Spire 5, SpireTop 5, IceLake 1, ShaftCore 1, ShaftGuard 1, ShaftLanding 1, plus 4 `HG_Warp_*` markers. Runs from about y 3 down to −240. |
| `HG_HollowLanterns_Detail` | 193 | Decoration pass: 164 children — GlowCaps, RootClump, SporePod, Rod, Scree, `LanternFungus` and `GillFungus` models. The `LanternFungus` models carry `SwayRoot` and a `Sway` attribute. |
| `HG_HollowLanterns` | 8 | Mesh kit copy: a `Meshes` folder holding FungusStem, FungusCap, GillDisc, RootClump, Scree, SporePod, GlowCaps, BridgeStone. |
| `Mundane_Lion` | 17 | A leftover player character (R15, 17 parts) with `Health` and `Animate`. Its `PlayerGui` holds a `Freecam` ScreenGui. |
| `HG_Beta_Link` | 7 | The travel gate: ArchTop (with PointLight `GateGlow`), ArchLeft, ArchRight, SignPostL, SignPostR, `ReturnPad` (ProximityPrompt `ReturnPrompt`), `MapSign` with SurfaceGui text "HOLLOW LANTERNS" and "RETURN GATE". |
| `SpawnLocation` | — | At (0, 0.5, −10), `Enabled = true`, `Neutral = true`. |
| `Terrain`, `Camera` | — | Standard. |

### W03 — Lost Meridian

| Top-level node | Parts | What the name and contents say it is |
|---|---|---|
| `HG_DeepCaverns` | 613 | Three caves: `CavernA_FloodedHall` 222, `CavernB_BrokenColumns` 197, `CavernC_Chasm` 194. |
| `HG_LostMeridian` | 456 | The ruin: `Meshes` 28, `Terrain_HG` 0 (empty folder), `Architecture` 247, `Detail` 42, `Props` 95, `Lighting` 44. Architecture children start with Avenue, Terrace, GrandStair, Vault, ReturnGallery. |
| `Mundane_Lion` | 17 | The same leftover character, with `Health`, `Animate` and the `Freecam` GUI. |
| `HG_Beta_Link` | 7 | The same travel gate, sign text "LOST MERIDIAN" and "RETURN GATE". |
| `SpawnLocation` | — | At (0, 0.58, 0), `Enabled = true`, ground under it at y −2 (terrain, material Ground). |
| `HG_Warp_W03_To_W01`, `HG_Warp_W03_To_W02`, `HG_Warp_W03_To_Town`, `HG_Warp_W03_Deep` | 4 parts | Warp markers left at Workspace top level here, not inside `HG_LostMeridian` as in W02. |

W03 Lighting holds a default set (Sky, SunRays, Atmosphere, Bloom, DepthOfField) plus the map set
(`HG_Lost_Atmosphere`, `HG_Lost_Color`, `HG_Lost_Bloom`, `HG_Lost_DOF`); W02 holds Sky plus the four `HG_Hollow_*`
effects.

## 2. Every Script, LocalScript and ModuleScript in the place

Roblox default modules under `StarterPlayer.PlayerModule`, `StarterPlayerScripts.RbxCharacterSounds` and `CoreGui`
are excluded.

### W02 — 11 scripts

| Path | Class | Lines | Disabled | Kind |
|---|---|---|---|---|
| `ServerScriptService.HG_ReturnToTown` | Script | 25 | false | Map machinery: the travel gate. `ReturnPrompt.Triggered` calls `TeleportService:TeleportAsync(102583151469622, {player})` with a 3 second per-player cooldown; on error it warns and shows "Return failed" for 2 seconds. Sets `HG_Beta_Link` attribute `ReturnReady`. |
| `ServerScriptService.HG_Hollow_Sway` (three copies, same name) | Script | 24 each | false | Map machinery: tweens each detail model's `SwayRoot` between two small angles, 7 second loop. Three copies run the same tween on the same roots. |
| `ServerStorage.HG_Hollow_BuildScript` | ModuleScript | 499 | n/a | Map machinery, build time: the generator that lays the cavern route. Not required by any running script. |
| `ServerStorage.DetailRun` | ModuleScript | 499 | n/a | The same generator under a second name. Not required. |
| `ServerStorage.HG_Hollow_Look` | ModuleScript | 458 | n/a | Map machinery, build time: lighting and post-processing setup. Not required. |
| `ServerStorage.HG_Hollow_MeshProps` | ModuleScript | 436 | n/a | Map machinery, build time: mesh kit props. Not required. |
| `Workspace.Mundane_Lion.Health` | Script | 20 | false | Default character health script of the leftover character. |
| `Workspace.Mundane_Lion.Animate` | LocalScript | 972 | false | Default character animation script of the leftover character. |
| `Players.Mundane_Lion.PlayerGui.Freecam.FreecamScript` | LocalScript | 1918 | false | Camera tool left in the leftover character's PlayerGui. Not map machinery, not our code. |

### W03 — 5 scripts

| Path | Class | Lines | Disabled | Kind |
|---|---|---|---|---|
| `ServerScriptService.HG_ReturnToTown` | Script | 25 | false | Map machinery: same travel gate as W02, byte for byte in behaviour (place 102583151469622, 3 second cooldown). |
| `ReplicatedStorage.HG_LostMeridian_MapConfig` | ModuleScript | 23 | n/a | Design data only: rim, floor, terrace, stair, avenue, vault, gallery, pit dimensions and stone/timber/iron colours. |
| `Workspace.Mundane_Lion.Health` | Script | 20 | false | Default character health script of the leftover character. |
| `Workspace.Mundane_Lion.Animate` | LocalScript | 972 | false | Default character animation script. |
| `Players.Mundane_Lion.PlayerGui.Freecam.FreecamScript` | LocalScript | 1918 | false | Camera tool in the leftover character's PlayerGui. |

Summary: the only **map machinery that runs** is the travel gate plus (W02) the sway tween. Everything else is
the leftover character and its default scripts, or build-time modules that nothing requires.

## 3. Everything whose name starts with `HG_`

**W02 (79 nodes).** Containers: `Workspace.HG_Hollow_Deep`, `Workspace.HG_HollowLanterns_Detail`,
`Workspace.HG_HollowLanterns` (with its `Meshes` and `HG_Hollow_*_A` / `*_A_Node` copies),
`Workspace.HG_Beta_Link`, `ReplicatedStorage.HG_Beta_PlaceInfo` (MapKey `HollowLanterns`, DisplayName
`HOLLOW LANTERNS`, BuildState "Map built: terrain route, three side passages, detail and lighting.",
TownPlaceId 102583151469622, PublishedPlaceId 0), `ServerStorage.HG_VisualImports`,
`ServerStorage.HG_MapBuild_Backup`, `ServerStorage.HG_HollowLanterns_Concept_Info`,
`ServerStorage.HG_HollowLanterns_Concept_Archive`. Scripts: `HG_ReturnToTown`, `HG_Hollow_Sway` ×3,
`HG_Hollow_BuildScript`, `HG_Hollow_Look`, `HG_Hollow_MeshProps`. Markers: `HG_Warp_W02_To_W01`,
`HG_Warp_W02_To_W03`, `HG_Warp_W02_To_Town`, `HG_Warp_W02_Deep` (each `CanCollide = false`,
`Transparency = 1`, attribute `WarpTo`). Lighting: `HG_Hollow_Atmosphere`, `HG_Hollow_Color`,
`HG_Hollow_Bloom`, `HG_Hollow_DOF`. Several `...Debugger` folders are also present.

**W03 (fewer nodes).** Containers: `Workspace.HG_LostMeridian`, `Workspace.HG_DeepCaverns`,
`Workspace.HG_Beta_Link`, `ReplicatedStorage.HG_Beta_PlaceInfo` (MapKey `LostMeridian`, DisplayName
`LOST MERIDIAN`, BuildState "Link skeleton. Map not built.", TownPlaceId 102583151469622, PublishedPlaceId 0),
`ReplicatedStorage.HG_LostMeridian_MapConfig`, `ServerStorage.HG_VisualImports`,
`ServerStorage.HG_MapBuild_Backup`, `ServerStorage.HG_LostMeridian_Concept_Info`. Scripts:
`HG_ReturnToTown`. Markers: the 4 `HG_Warp_W03_*` parts named above (each `WarpTo` attribute, no collision,
transparency 1). Lighting: `HG_Lost_Atmosphere`, `HG_Lost_Color`, `HG_Lost_Bloom`, `HG_Lost_DOF`.

## 4. Spawn locations

- **W02:** one `Workspace.SpawnLocation` at (0, 0.5, −10), enabled, neutral. **It has no floor under it.** A
  downward raycast from the spawn reaches `HG_Hollow_Deep.Terrace` at y −108 after 108.5 studs, and the only
  collidable parts within 25 studs in x and z are the `ReturnPad` at y 0.5 (beside it, not under it) and that
  terrace. Read voxels also show terrain solid in 4 of the 9 columns of a 12 stud box around the spawn, from
  y 18 down to −38, so the spawn stands in a slot at the face of a rock wall with air below.
- **W03:** one `Workspace.SpawnLocation` at (0, 0.58, 0), enabled, neutral, with ground 2.6 studs below it at
  y −2. This spawn is sound.

## 5. Does either place run our code?

**No, neither.** Exhaustive checks: no `CardArt`, `CardArtIds`, `GirlCards`, `ServerGuard`, `Config` or HUD
module exists in either place; no script source contains `CardArt`, `GirlCards`, `ServerGuard`, `HUD`,
`Hidden Gems` or `Mica`; `ReplicatedStorage` holds only `HG_Beta_PlaceInfo` (and `HG_LostMeridian_MapConfig` in
W03); `StarterGui` and `StarterPack` are empty; no script mentions `DataStore`, `MessagingService`,
`MemoryStoreService` or `GetJoinData`. The `HG_` prefix is our naming convention, but every `HG_` node found is
map building or the travel gate, not game code.

## 6. What a player can do there right now

- **W02:** stand at the gate arch at the top of the cavern, walk the built route down through 144 terraces and
  64 spiral steps past lanterns, glow caps and ice shards, and walk back up. Pressing E at the `ReturnPrompt`
  teleports the player to the BETA town place. There is no pickaxe, no ore, no card, no HUD and no other
  interaction: one prompt in the whole place.
- **W03:** stand on the ruin floor at (0, 0, 0), walk the avenue, grand stair, vault and return gallery and the
  three deep caverns (flooded hall, broken columns, chasm). Pressing E at the `ReturnPrompt` teleports to the
  BETA town place. Same absence of tools, ore, card and HUD.

## 7. Broken on sight

1. **W02 spawn floats 108 studs above the floor.** Nothing collidable lies under (0, 0.5, −10); the nearest
   terrace is at y −108. A player who spawns there falls the whole way. Fix is a floor part or a lower spawn,
   not done in this read-only pass.
2. **W02 spawn is inside a rock face.** Terrain is solid in 4 of 9 columns of the 12 stud box around the
   spawn from y 18 to −38, so the spawn sits in a slot at the wall.
3. **All eight `HG_Warp_*` markers are inert.** Each has a `WarpTo` attribute, but no script in either place
   reads `WarpTo` or connects to a warp's `Touched`. The only working link is the `ReturnPrompt` teleport, and
   it points at the BETA place id.
4. **W03's `HG_Beta_PlaceInfo.BuildState` is stale.** It reads "Link skeleton. Map not built." while the place
   holds 1099 parts and a finished 456 part ruin. The map sign therefore describes the place wrongly.
5. **`HG_LostMeridian.Terrain_HG` is an empty folder** — the terrain for the ruin was not placed in it.
6. **A leftover character is in both places.** `Workspace.Mundane_Lion` (17 parts, unanchored) with its default
   `Health` and `Animate` scripts, plus a 1918 line `Freecam` LocalScript sitting in its `PlayerGui`. This will
   ship with the place as-is.
7. **Three duplicate `HG_Hollow_Sway` scripts** in W02 tween the same `SwayRoot`s three times per loop. W02 also
   keeps the mesh kit in three places (`Workspace.HG_HollowLanterns`, `Workspace.HG_Hollow_Deep`,
   `ServerStorage.HG_VisualImports`) and `ServerStorage.DetailRun` duplicates `HG_Hollow_BuildScript` (499 lines
   each). Duplication only; nothing is broken by it.
