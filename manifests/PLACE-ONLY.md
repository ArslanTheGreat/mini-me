# Names that live only in the BETA place

A recorded place-only object is a debt, not a truth. Each one needs a repo record, or a decision to rebuild it from the repo. This file is a ledger, not a licence: it lets the gate open while the debt is unpaid, and it never makes the place the source of truth.

Read by `tools/truth_check.py`. A name listed here counts as held by the repo, because the repo now holds a record of it, its owner and its gap. A name here that is not on the place side prints as `gone from place`. Delete a row only when the debt is paid, and say on the board what paid it.

| name | what it is | who built it | where it lives | what it would take to have a repo record | status |
|---|---|---|---|---|---|
| HG_Ores | ore bodies for mining; v900 has 136 models (84 old + 52 new), including 12 rim ores HG_Ore_Rim_01..12 (unconfirmed) | Boofy | BETA place Workspace.HG_Ores | a script that builds them, or a `.rbxlx` extract | unconfirmed |
| HG_TownFloorPatch | a floor patch over a seam in the town (unconfirmed) | Boofy | BETA place | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_MarketStairKerb | the kerb at the market stair (unconfirmed) | Boofy | BETA place | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_PromenadePocketFill | fill for a pocket in the promenade (unconfirmed) | Boofy | BETA place | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_GateTerrace | a terrace at the gate, missing from a fresh Studio (unconfirmed) | Boofy | BETA place | a script or build rule, or a decision to rebuild it from the repo | unconfirmed |
| HG_Warp | the warp model that `HG_Warp_*` instances hang from (unconfirmed) | Boofy | BETA place | the `.rbxlx` extract, since `ServerScriptService/HG_Warp` is the script | unconfirmed |
| NeckGuard | a neck guard, probably a rig or accessory fix (unconfirmed) | Boofy | BETA place | a script, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_01 | rim ore model 1 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_02 | rim ore model 2 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_03 | rim ore model 3 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_04 | rim ore model 4 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_05 | rim ore model 5 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_06 | rim ore model 6 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_07 | rim ore model 7 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_08 | rim ore model 8 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_09 | rim ore model 9 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_10 | rim ore model 10 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_11 | rim ore model 11 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_Ore_Rim_12 | rim ore model 12 of 12 on the abyss entry cliff ring (v885) | Boofy | BETA place Workspace.HG_Ores | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| Miner bridge deck crossing | west rim bridge models in HG_Town_G0.HG_WellmouthWalkways; walkable to the last cliff, rim y about 174 (v885) | Boofy | BETA place Workspace.HG_Town_G0.HG_WellmouthWalkways | a script that builds them, or a `.rbxlx` extract | unconfirmed |
| BridgeDeck crossing | east rim bridge model in HG_Town_G0.HG_WellmouthWalkways; walkable to the last cliff, rim y about 175 (v885) | Boofy | BETA place Workspace.HG_Town_G0.HG_WellmouthWalkways | a script that builds it, or a `.rbxlx` extract | unconfirmed |
| HG_FieldGapFill | anchored Grass part closing the town-field gap; 480x60x460 at 4560,-19,1090, top y=11 (v885) | Boofy | BETA place Workspace.HG_Fields | a script or build rule that places it, or a `.rbxlx` extract | unconfirmed |

## Ore layout in the live v900 BETA place

Recorded 2026-12-19 from the live Edit-mode place (102583151469622, v900, unpublished). These ores
live only in `Workspace.HG_Ores`; the repo holds names and counts, not a builder script or `.rbxlx`.

- Total: **136 ores** in `Workspace.HG_Ores` (84 adjusted existing models + 52 new models).
- Band 0 (0-1850 studs from spawn 4000,812): **27** ores, all grade I low rarity.
- Band 1 (1850-2400): **25** ores, all grade I, high rarity allowed.
- Band 2 (2400-2900): **16** ores: **11 Q1 and 5 Q2**.
- Band 3 (2900-3450): **36** ores: **16 Q1 and 20 Q2**.
- Band 4 (>3450): **32** ores: **9 Q1 and 23 Q2**.
- New v900 names: **`HG_Ore_Cluster_07..31`** (25 models) and **`HG_Ore_Seam_08..34`** (27 models).
  Existing `HG_Ore_Cluster_01..06` and `HG_Ore_Seam_01..07` stay.
- **No grade III exists on this map yet.** The live map has only Quality 1 and 2; maxGrade is 2 on
  every band. Grades III to V are still missing from this map.
- Rules: `OreType`, `Quality`, `Map="Wellmouth"`, `RespawnSeconds` (30 for Q1, 120 for Q2);
  `Config.economy.oreDistanceBands` sets health/hits by distance; `oreLowRarity = {Ember,Gale,Tide,Verdant}`,
  `oreHighRarity = {Radiant,Umbra}`.
