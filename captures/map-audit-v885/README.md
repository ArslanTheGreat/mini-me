# BETA v885 place-only map record (2026-12-19)

Source: live BETA place `102583151469622`, saved as unpublished v885 at 07:31 ET.
Read from the open Studio Edit datamodel only. Studio was not edited, saved or published for this sync.

## Script-backed changes (in repo `projects/hidden-gems-beta/src`)

- `server/TownFolk.luau`: added the missing `end` around line 1072 so the script compiles.
- `server/VillageCavern.luau`: `Cavern.start()` is surface-only. It builds only `Workspace.WellmouthWayfinding`
  with the `Beam well` sighting beam at `(4195, 3, 782)` and starts the surface services.
  It creates no `VillageCavern` folder, mine tiers, seams, nodes, hooks or tags.
- `server/Guidance.luau` / `client/GuidanceHud.luau`: removed the `dark_tier` step, `DARK_SPOT` and mine
  beam references. `five_seams` is `BREAK FIVE ORE SEAMS` (nearest ore, no beam); `first_girl` is
  `VISIT THE DEEP WELL`; daily `sweep` is `FELL A WHOLE ORE NODE` and completes on an ore node
  (`tier == "node"`). `seamSpot` searches `Workspace.HG_Ores` and `Workspace.BETA_Nodes`; `coreSpot`,
  quest-giver setup and the HUD beam check `Workspace.WellmouthWayfinding` first. The finished chain
  target `Q_Target` is the Deep Well. Repo NPC hints, save guards and HUD caching are kept.
- `server/OreRevamp.luau`: reports every ore hit to `Guidance.seamBroke(player, "ore")` or
  `Guidance.seamBroke(player, "node")` before incrementing the seam count, and marks the node `Spent` on
  the last seam. The live-only `DiverIntro.breakOre` hook is not copied because `DiverIntro` is not in
  this repo.
- `server/AreaLight.luau`: computes `mineExists = workspace:FindFirstChild("VillageCavern") ~= nil` and
  wraps the mine-mouth/tier lights and pit mist in `if mineExists then`.
- `server/RusticLook.luau`: no longer calls `Look.mineLight()`; no mine lights or braziers.
- `server/Clutter.luau`: retired the mine-mouth and tier-one clutter plan.

## Place-only objects added or changed in live v885

### Rim ore models

`Workspace.HG_Ores` has 84 ore models in v885, including 12 rim ore models `HG_Ore_Rim_01` through
`HG_Ore_Rim_12`. Recorded in `manifests/PLACE-ONLY.md`.

| model | position (x, y, z) |
|---|---|
| HG_Ore_Rim_01 | 3380.0, 174.4, -1320.0 |
| HG_Ore_Rim_02 | 3060.0, 174.4, -1040.0 |
| HG_Ore_Rim_03 | 3140.0, 174.9, -880.0 |
| HG_Ore_Rim_04 | 2860.0, 174.9, -560.0 |
| HG_Ore_Rim_05 | 2980.0, 174.9, -240.0 |
| HG_Ore_Rim_06 | 3220.0, 175.5, 160.0 |
| HG_Ore_Rim_07 | 4810.0, 174.5, -1160.0 |
| HG_Ore_Rim_08 | 4650.0, 174.9, -960.0 |
| HG_Ore_Rim_09 | 4970.0, 174.9, -840.0 |
| HG_Ore_Rim_10 | 4850.0, 174.9, -480.0 |
| HG_Ore_Rim_11 | 5010.0, 174.5, -160.0 |
| HG_Ore_Rim_12 | 4930.0, 174.4, 160.0 |

### Cliff-ring bridges

Inside `Workspace.HG_Town_G0.HG_WellmouthWalkways` (24 children in v885), the west and east rim bridge
models are:

| model | parts | bounds |
|---|---|---|
| Miner bridge deck crossing (west, 3 crossing models) | 52 | X 3170..3364, Y 126..174, Z 197..463 |
| | 35 | X 3344..3477, Y 39..127, Z 372..571 |
| | 17 | X 3119..3190, Y 170..174, Z 175..263 |
| BridgeDeck crossing (east) | 353 | X 4358..4433, Y 89..175, Z -1075..-927 |

The rim is walkable to the last cliff at rim y about 174-175. Recorded in `manifests/PLACE-ONLY.md`.

### Town-field gap fill

`Workspace.HG_Fields.HG_FieldGapFill`: anchored part, size `480, 60, 460`, position `4560, -19, 1090`,
top y = 11, material `Grass`, color `0.321569, 0.470588, 0.235294`. It closes the gap between town and
the grassy field. Recorded in `manifests/PLACE-ONLY.md`.

### Removed mine objects (confirmed absent in Edit v885)

- `Workspace.VillageCavern` = nil
- `Workspace.R9_MineMouthFill_1` = nil
- `Workspace.R9_MineMouthFill_2` = nil
- `Workspace.R9_MineMouthFill_3` = nil
- `Workspace.R9_VaultEntryFill_1` = nil
- No under-town mine folder, seams, nodes, hooks, tags, mine clutter, brazier rig, old mine lights or pit mist.

## Checks

- `/tmp/luau/luau-compile.exe --null` passed (exit 0) on all 8 merged scripts:
  `TownFolk`, `VillageCavern`, `Guidance`, `GuidanceHud`, `OreRevamp`, `AreaLight`, `RusticLook`, `Clutter`.
- Repo baseline `TownFolk` failed compile at line 1287 (`Expected 'end'`) before the fix.
- Edit v885 object check confirmed the values above and all removed mine object names nil.
