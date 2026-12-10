# The village world — what is actually in `HidDen Gems [BETA]`

Guard that passed this pass:

```
GameId=10783977372  PlaceId=102583151469622  Name=Place2  WorkspaceBaseParts=18497
```

This is the shared BETA experience. Everything below is measured from
`village-datamodel.json` in this folder. The file is 5,028,358 bytes, it parses as JSON, and
101 of 101 checksum windows match the Studio string byte for byte.

## Numbers

| item | value |
| --- | --- |
| BaseParts in Workspace | 18,497 |
| BaseParts in the whole DataModel | 18,509 (the last 12 are the Studio view selector in CoreGui) |
| Workspace descendants | 21,929 |
| Scripts | 42 (26 in chests, 8 in `ServerScriptService/BetaServer`, 2 client, 2 shared, 4 in cabins) |
| SurfaceAppearance | 1 |
| MaterialVariant | 0 |
| Decals / Textures | 8 (2 spawn decals, 6 Studio view-selector faces) |
| Terrain solid voxels | 0 |
| Terrain water voxels | 0 |
| World bounds (parts) | x −494.6 to 5342.7, z −1674.3 to 1160.5 |
| Height (useful parts) | y −1,307 to 402.8. 95 parts sit at y < −1,000; they are a far backdrop |
| SpawnLocation | (4019, −115.76, 409) |

## Top-level children of Workspace

| folder | children | descendants |
| --- | --- | --- |
| `HG_Town_G0` | 49 | 19,453 |
| `Foliage` | 69 | 780 |
| `Tools` | 6 | 634 |
| `Cabins` | 3 | 511 |
| `ConstructionZone` | 8 | 344 |
| `Billboards` | 6 | 123 |
| `Props` | 9 | 73 |
| `Terrain` | 0 | 0 |
| `SpawnLocation` | 0 | 0 |
| `Camera` | 0 | 0 |

The world is made of parts only. There is no terrain at all, so every cliff, ledge and bank is a
part cluster.

## The town, by group

| group | parts |
| --- | --- |
| `HG_HangingGardens` | 2,921 |
| `HG_Wellmouth_Workings` | 2,346 |
| `HG_WellmouthWalkways` | 2,075 |
| `HG_Verdant_Pass` | 1,679 |
| `HG_Abyss` | 1,313 |
| `HG_CliffFoundations` | 934 |
| `HG_SpringveilFalls` | 793 |
| `HG_Town_Dressing` | 597 |
| `HG_Gloaming_Reach` | 524 |
| `HG_Town_G8_Ground` | 466 |
| `HG_SunlitQuarter` | 460 |
| `HG_SwitchbackWorks` | 360 |
| `HG_Giant_Trees` | 312 |
| `HG_AbyssVeil` | 243 |
| `HG_Town_G2_Street` | 233 |
| `HG_SwitchbackMistGarden` | 223 |
| `HG_EastTerraceCrossing` | 214 |
| `HG_LaneGarden` | 168 |
| `HG_Town_G3_Landmarks` | 164 |
| `HG_RimGeology` | 118 |

48 groups in total. Houses are built from roof and wall pieces rather than whole house models:
`Roof slope` 102, `Cone roof` 40, `Pitched roof` 16, `RimRoofR`/`RimRoofL` 44 each. Red roofs
dominate: 122 red parts against 64 teal and 104 other. The three most used roof colours are
RGB (164, 76, 51) ×54, (168, 92, 70) ×45 and (86, 132, 118) ×44 — that last one is the teal.

## The waterfall

`HG_SpringveilFalls/Springveil cascade` holds **513** water parts: `Water sheet` 480,
`Curl of whitewater` 33, plus 18 `FallWater` pieces in `HG_Gloaming_Reach/ReachFalls`. The falls
run from (3926, −1307, −1207) to (4350, 174, −101). Water is 18 parts with `Material.Water` and
the rest 513 are `SmoothPlastic` sheets, and the 18 `Water` parts are the transparent ones at 0.15. This is the tallest thing in the world:
1,481 studs of drop.

## The mine works — this is where our cavern belongs

`HG_Wellmouth_Workings` is a mining district already: 2,346 parts with three headframes,
`Ore winding tower 1`, `2` and `3`, 39 parts each.

| tower | centre | bounds |
| --- | --- | --- |
| `Ore winding tower 1` | (3937.9, 40.5, 715.6) | x 3929.8–3943.7, y −18 to 54.8, z 706.9–729.3 |
| `Ore winding tower 2` | (4135.8, 48.9, 696.2) | x 4129.4–4144.2, y −18 to 64.8, z 688.1–710.5 |
| `Ore winding tower 3` | (4188.5, −95.8, 386.3) | x 4181.5–4194.5, y −139 to −84.2, z 377.8–399.5 |

The waterwheel is there too: `Wheel rim` 48 and `Wheel spoke` 24 parts belong to towers 1 and 2,
and an `Iron wheel` set of six sits in `Rim herb beds and assay yard` at (4176–4192, −118, 397–403).
The three miners' decks are separate: `Miner bridge deck` at (3154.3, 172.4, 219.1) 22 × 2.2 × 73.3,
(3410.0, 83.0, 471.6) 22 × 2.2 × 183.9 and (3266.6, 149.9, 329.9) 22 × 2.2 × 251.0.

### Where a mine entrance fits

**Beside `Ore winding tower 1`, at about (3941, 44, 722), facing the town.** Reasons with numbers:

1. A headframe is already there, so the mouth reads as the shaft that tower serves. No new
   landmark is needed.
2. The rim ledge it stands on is at y ≈ 40 to 55, above the spawn at y −115.76. A player walks
   up the existing close switchbacks and enters the hill, rather than falling into a hole in the
   town square.
3. The first tier can start at y ≈ 8 (32 studs down) and step down 42 studs per tier: timber at
   y −34, dark at −76, vault at −118 — the same spacing as the tier table we already have.
4. Tower 3 is already sunk to y −139, which shows the hill has depth under it. The cavern can run
   west from tower 1 toward tower 3 without breaking the town floor.

Alternative if tower 1 is too close to housing: `Miner bridge deck` at (3154.3, 172.4, 219.1) is a
ready-made adit platform on a cliff face with nothing built behind it.

## Materials in use

| material | parts | | material | parts |
| --- | --- | --- | --- | --- |
| Grass | 4,426 | | Concrete | 537 |
| Slate | 3,260 | | Cobblestone | 510 |
| Wood | 2,896 | | Neon | 424 |
| SmoothPlastic | 1,789 | | Glass | 253 |
| WoodPlanks | 1,167 | | Plaster | 227 |
| Limestone | 899 | | Fabric | 208 |
| Metal | 896 | | Brick | 112 |
| Rock | 654 | | Plastic | 97 |

Rarer: Ground 64, Water 18, Sand 17, CorrodedMetal 16, DiamondPlate 15, Ice 14, Sandstone 6,
LeafyGrass 3, Marble 1. **Grass, Slate, Wood, Slate-roof red and Limestone are the palette.**
That matches `Basalt` poorly, so the cavern rock family should stay `Slate`/`Rock` and only the
vault tier may go darker.

Shapes: Block 12,030, Ball 2,367, Cylinder 337, other classes 3,775. Anchored 18,468 of 18,509.
CanCollide 8,304 — more than half the world is decoration. 1,173 parts are transparent.

## Textures

One `SurfaceAppearance`, on a test model: `HG_Town_G0/HG_TextureTest_LightFae/LightFaeTrial`.
PBR set: colorMap `rbxassetid://110482566110367`, normalMap `rbxassetid://93708809638806`,
roughnessMap `rbxassetid://126941415361240`, metalnessMap `rbxassetid://79041319867030`,
alphaMode `Overlay`. **No MaterialVariants exist**, so all surface variation is per-part colour
and material. Eight decals: the two spawn banners (`rbxasset://textures/SpawnLocation.png`) and six
Studio view-selector faces.

Skybox: `rbxassetid://6444884337` on four sides, `6412503613` up, `6444884785` down, sun
`6196665106`, moon `6444320592`, 3,000 stars. Lighting: ClockTime 14, Brightness 2, Ambient
black, OutdoorAmbient (128,128,128), FogEnd 100,000, GlobalShadows on, EnvironmentDiffuse and
Specular 0, ShadowSoftness 0.2. No Atmosphere object.

## Props, foliage, cabins and the rest

- `Foliage` 780 parts in 69 models: `Maple Tree`, `Pine Tree`, `Overhanging frond` (954 parts of
  plant life), `Layered canopy` 470.
- `Cabins` 511 parts: `StarterCabin` 168, `Cabin1` 109, `Cabin2` 109, each with a chest.
- `Tools` 634 parts: six reward chests — Firefly jar, Acceleration Coil, Invisibility Cloak,
  Gravity Coil, Cyclotron, Teleport. 26 scripts live here.
- `ConstructionZone` 344: `Room`, `Props`, `Walls`, `IncompleteHouse`, `TwoFloorHouse`,
  `BuildingMaterials`, `Bridge`, `Signs`.
- `Props` 73: `Simple Bridge` 23, `Torch` 14, `Fence` 13.
- `Billboards` 123 parts in 6 models.

## The place already has a game in it

Scripts under `ServerScriptService/BetaServer`: `Save` (1,752 chars), `Nodes` (3,505),
`MiningService` (3,184), `Boot` (1,255), `PlaceLinks` (456), `GateLinks` (3,464), `Inventory`
(5,818), `ItemVisuals` (5,808). Shared: `Config` (3,829), `Mining` (1,745). Client: `HUD` (2,712),
`Loadout` (4,319).

**There is already a `MiningService` and a `Save` module.** Our loop must extend those, not add a
second one, or saves and progression split in two. Full sources are in `scripts/`.

## What is proven and what is not

Proven: the guard passes on GameId 10777372; the dump is byte-exact against Studio; 18,509 parts,
42 scripts, 1 SurfaceAppearance, 0 MaterialVariants, 8 decals, no terrain voxels.

Not proven: nothing has been rebuilt or played in this world yet. `VillageMap.luau` does not exist.
The cavern is still pointed at the old 70-part place, and no mining loop runs here.
