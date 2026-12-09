# Whole-World Asset Forge (v59)

This document records the v59 art-production pass for Hidden Gems. It applies the
same asset process to every named visual family. It is not a gameplay release and it
does not replace the live v58 place.

## Scope

The catalog holds **116 assets in 10 families**:

| Family | Count | Runtime owner |
| --- | ---: | --- |
| Gems | 21 | `Boot.make_deposit`, `AbyssWorld` |
| Cards | 12 | `CardDeck` |
| Muses | 12 | `MuseCompanion` |
| Wildlife | 6 | `Wildlife.luau` |
| Mythicals | 3 | `LivingWorld.luau` |
| Warden | 1 | `CinderCore.build_warden` |
| Characters | 14 | `Characters`, `Wayfarers`, `RegionNPCs` |
| Vehicles | 7 | `VehicleBay` |
| Tools | 11 | `Pickaxe`, `ToolFactory` |
| Places | 21 | `Archipelago`, `AbyssWorld`, `CinderCore`, expeditions |
| Abyss structures | 8 | `AbyssWorld` |

The counts are checked by `scripts/world_forge/check.py` and
`tests/AssetForge.spec.luau`. The catalog source is
`projects/hidden-gems/assets/forge/catalog.json`; the generator is
`scripts/world_forge/build_catalog.py`.

## Process

Each asset has one Markdown sheet under `assets/specs/forge/` with:

1. A Hero view. The Hero view is absolute ground truth.
2. An orthographic Turnaround view.
3. An Exploded structural view that keeps the pivot and interaction socket.
4. Seven numerical points: bounding box, proportions, part count, palette,
   glow and VFX, motion, and conflict resolution.
5. Collision, LOD and pivot rules.
6. One stable runtime owner.

No runtime code may invent a visual asset that has no catalog entry.

## Individual design

The first pass was too templated: all 21 gems shared one cluster and all 8
structures shared one footprint. The current pass gives each gem its own geometry
and each structure its own plan:

- Gems include a six-sided column, crossed blades, a petal blossom, a wreath, a
  helm, a chisel, a sun shaft, a prism, a pearl orb, a ribbon, a fin, a spear, a
  fan, a geode and a split shard.
- Structures include a pier and dive gantry, a geodesic air-dome, a long research
  hull, a sub cradle, a lift tower, a vent cathedral, a forge dock and a caldera
  forge.
- Cards and Muses vary by rarity in layout, orbit count and halo.

Every gem and structure has a distinct feature signature. The check fails if the
catalog count or required family coverage drops.

## Original meshes

`scripts/blender/build_world_forge.py` reads the catalog and builds **83** meshes.
The other 33 entries are cards, maps and layouts, so they are not single meshes.

Output:

- `assets/original/world/<family>/<id>.glb`
- `assets/original/world/<family>/<id>.blend`
- `assets/original/world/manifest.json`
- 14 family contact previews

The pack contains **27,044 triangles** and **2,213,544 GLB bytes**. Every GLB is
re-imported in a clean Blender scene and must have one mesh, positive dimensions,
the authored bounding box and the same triangle count. The manifest records a
SHA-256 for each GLB and the catalog hash.

The meshes are original generated geometry with flat catalog colours. They use no
external mesh, image, texture or font. They are **not uploaded to Roblox**.

## Not in this catalog

This pass covers 116 original visual assets with authored models or world layouts. It
does not claim every decorative instance in the old map. These remain outside the
catalog and keep their existing owners:

- the licensed KayKit cave props and forest ring;
- waystones and echo wisps, which are small Field Guide markers;
- companion miners and the meadow herd, which reuse character/creature bodies;
- pickaxe pads and expedition gates, which are interaction fixtures;
- the quarry hub, volcano island, 10 outposts and 9 docks, which are map
  placements already owned by `WorldPlan`;
- HUD cards, Muse local effects and sound emitters.

The whole-map plan still owns those placements. The catalog owns the named visual
families that were redesigned in this pass.

## Runtime bridge

`src/shared/AssetForgeMap.luau` maps a runtime identity to a catalog entry.
`src/server/AssetForgeRuntime.luau` scans the built world and:

- tags every matched model or folder with `ForgeSpecId`, `ForgeFamily`,
  `ForgeLabel`, `ForgeHero`, `ForgeMeshable` and the runtime owner;
- adds one thin catalog-coloured base ring to each crystal vein; it does not add
  a generic shard fan because the 21 gem bodies now have different silhouettes;
- adds one catalog-coloured cosmetic fin to each wildlife model;
- tags pickaxes and utility tools at creation;
- publishes `ForgeAssetCount`, `ForgeMappedCount`, `ForgeInstanceCount`,
  `ForgeUnmappedCount`, `ForgeUntaggedCount`, `ForgeCandidateMisses`, `ForgeUnmappedSamples`,
  `ForgeCoverage`, `ForgeFamilies`, `ForgeMeshCount`, `ForgeCatalogProblems` and
  `ForgePlanProblems` on the world folder.

`ForgeUnmappedCount` counts every model and folder with no catalog tag, not only
recognised candidates. `ForgeCandidateMisses` is the smaller set of runtime objects
that looked like a catalog family but had no sheet. This keeps a low miss count from
hiding untagged props.

The runtime does **not** replace old primitive bodies with the new GLBs. There is no
Roblox asset ID, so the bridge is identity, a ring and a fin until an approved upload.

The bridge is guarded by `pcall` in `Boot.build_world`. A visual gap warns; it never
stops the mine, saves or vehicles. The added parts are anchored, non-colliding and
non-queryable. Gameplay, authority and rewards are unchanged.

`tests/AssetForgeRuntime.spec.luau` proves every gem, creature, character, vehicle,
tool, place and structure resolves to one catalog sheet, and every mining and
marine gem name maps.

## Whole-world coherence

`src/shared/WorldPlan.luau` is the map-level contract. It has four layers and **48
owned places**:

- surface: seven islands, the quarry hub, the volcano, two Atlas annexes, docks,
  outposts and surface structures;
- sky: Skyreach, sky dock and sky outpost;
- ocean: six ordered marine bands and their structures;
- Cinder: three sealed tiers and the Warden arena.

The plan validates owners, clearances, vertical order, surface/sky separation,
marine band order and vehicle coverage. `tests/WorldPlan.spec.luau` passes. The
authored map spec is `assets/specs/world-plan.md`.

## Commands

```bash
cd lead-agent-system
python3 scripts/world_forge/check.py
cd projects/hidden-gems
../../.tools/luau tests/AssetForge.spec.luau
../../.tools/luau tests/AssetForgeRuntime.spec.luau
../../.tools/luau tests/WorldPlan.spec.luau
cd ../..
bash scripts/blender/run_blender.sh --background --python scripts/blender/build_world_forge.py
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
```

## Not proven

- The GLBs are local source assets. They are not Roblox MeshParts and no asset ID
  exists for them. The runtime still shows the old primitive bodies.
- No Studio viewport, phone, live server or multiplayer session was available.
- The runtime bridge was checked by strict analysis, module specs and a Rojo build,
  not by booting the built place.
- The generator previews prove silhouette and palette, not in-game framing, glow
  bloom, collision or mobile readability.
