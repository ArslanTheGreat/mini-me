# Glasswater Archipelago (v57)

This page is the operator summary for build **57**. The pure island plan is
`src/shared/ArchipelagoLayout.luau`; the server builder is
`src/server/Archipelago.luau`; the vehicle blueprints are `src/shared/Vehicles.luau`. The
authored hero/turnaround/exploded sheet is `assets/specs/frontier.md`.

## Seven islands, one ocean, one sky

The v54 connected 960 × 720 frontier is retired. Nine named biomes survive as seven
handcrafted land islands and the water/sky around them:

1. **Gateway Meadow** — island at `(1440, 0)`, radius 430.
2. **Whispering Pines** — `(898, 1126)`.
3. **Sunken Lake** — `(-320, 1404)`.
4. **Redstone Canyon** — `(-1297, 625)`.
5. **Frost Ridge** — `(-1297, -625)`.
6. **Ashen Reach** — `(-320, -1404)`.
7. **Mossback Highlands** — `(898, -1126)`.
8. **Glasswater Deeps** — the 3,980 × 3,980 ocean between them, with a reef at `(0, -18, 650)`.
9. **Skyreach** — a floating island at `(0, 330, 0)`, radius 430 (the same 860-stud footprint as a land island).

Every land island is 860 studs across (radius 430), centered on a **1,440-stud ring** around
the quarry harbor. The hub island is radius 300, so the smallest channel between the hub and
a land island is **470 studs**; the smallest channel between two land islands is at least
**182 studs**. `ArchipelagoLayout.validate()` rejects an overlap, a channel under 120 studs,
a dock that reaches beyond its island, or a sky island below Y 250.

The ocean surface is **Y −1.5**, the land tops are **Y 0**, and the sea floor is **Y −18**.
Eight irregular headland wedges per land island reach past the sand lip, and eight offshore
skerries break the foam ring; the sand beach is walkable and the lake pond is lowered into
its shore instead of floating above it. Scatter is landmark-aware: `ArchipelagoLayout.landmarks()`
reserves the authored content centre on all seven islands, plus the meadow gate, camp and cairn,
so a collidable tree cannot grow through a player-facing landmark.
A single **3,980 × 16 × 3,980** Terrain water volume (≈3.96M voxels, under the 4M voxel
budget) replaces the old dry ground. Seven sand shores, translucent shallow shelves,
foam emitters, buoys and a lighthouse make the water legible from the air.

## Hero view

The hero view is the **Glasswater Harbor** south pier at `(0, 1, 180)` looking south: the
quarry lighthouse, the ferry float at `(22, 314)`, the first channel buoy, the distant island
silhouettes, and the Skyreach waterfall falling from Y 330 on the right. The harbor board
must read as the route out of the quarry, and the water must read as open ocean, not a pond.

## Turnaround view

A 360° turn at the harbor shows the quarry wall and garage north, the harbor board and sky
lift east, the ferry pier and outpost south, and the meadow island's gate and cairn east-north.
Each land island carries a dock sign, a colored beacon and its own biome silhouette; the
Skyreach observatory and gold high-tor are visible above the hub.

## Exploded structural view

| Layer | Footprint | Surface | Contents |
| --- | --- | --- | --- |
| Land island shell | 860 diameter | Y 0 top | 2.2-stud grass cap, 10-stud rock shelf, 18-stud root/keel, 10 boulder lobes |
| Shallow shelf | 912 diameter | Y −1.44 | translucent shelf + sand beach + two foam emitters |
| Ocean | 3,980 × 3,980 | Y −1.5 | 16-stud Terrain water block, Y −18 sea floor, 24 rocks, 26 kelp, 21 buoys |
| Hub | 600 diameter | Y −0.05 top | quarry ring, garage at (−120, 90), harbor path, lighthouse, sky lift |
| Skyreach | 860 diameter | Y 330 top | observatory, high tor, pool, 340-stud waterfall, 12 floating shards, 5 cloud clusters |
| Reef | 260 × 220 | Y −18 floor | corals, four arches, shipwreck, boardwalk, glass dome, bubbles, sub outpost float |
| Docks | 9 piers + 10 outposts | Y 0.6 deck | 7 island ferries, hub ferry/skiff/sub, reef sub, sky Manta pad |

Seven-point numeric contract:

1. **Seven** land islands at radius **430** on a **1,440** ring; hub radius **300**; no two
   land islands closer than **860 + 120** studs.
2. World footprint **3,980 × 3,980**; ocean surface **Y −1.5**; land top **Y 0**; sea floor
   **Y −18**; Terrain volume **3,980 × 16 × 3,980**.
3. **Skyreach** radius **430** at **Y 330**; waterfall height **340**; high tor at
   `(-58, 330, -208)`; landing at `(0, 330, -270)`.
4. **Nine biomes**; the seven land scenes are the v54 handcrafted builders mounted, scaled
   and recentred. Glasswater Deeps is the ocean/reef; Skyreach is the sky island.
5. **Six vehicles** — buggy, Tideferry, skiff, rig, Glasswing sub, Sky Manta. The ferry is
   **level 1**, **four seats**, water mode, and holds the surface at **Y 0.1**.
6. **Eighteen surface seams** — two per land island, two reef at Y −16, two sky at Y 330.
7. **Legacy guide content** is mapped by `ArchipelagoLayout.place`: meadow/pines/lake/canyon/
   frost/ashen/mossback coordinates are scaled onto their islands; reef surface notes stand on
   the reef float; deep reef notes stay at Y −14; Skyreach notes land at Y 330+; Cinder Descent
   is unchanged.

## Travel

| Route | Vehicle | Unlock | Behaviour |
| --- | --- | --- | --- |
| Land | Dune Buggy | Lv 1 | Sprung wheels, 54 studs/s |
| Island crossing | Tideferry | Lv 1 | Four seats, water mode, 50 studs/s, holds Y 0.1 |
| Cave/hover | Glass Skiff | Lv 4 | Thruster hover, 44 studs/s |
| Heavy land | Core Rig | Lv 7 | Six wheels, 20 studs/s |
| Water | Glasswing Sub | Lv 5 | Holds Y −14 in the reef |
| Sky | Sky Manta | Lv 6 | Holds Y 402 above the pines, with Space/Shift climb and dive, 62 studs/s |

Water vehicles spawn **38 studs out from the outpost float** in open water and seat the player
from the pad, so a ferry or sub never starts inside the dock. Vehicle assemblies keep server
network ownership, `NoCollisionConstraint` wheel isolation, the one-live-vehicle/3-second gate,
and the archipelago-wide ±1,770-stud drive bounds. The garage is on the hub at `(-120, 0, 90)`.

## Legacy content mapping

`Discoveries`, `Wayfarers`, `Mythicals` and `Wildlife` still own their authored names, lore,
rewards and paths. The server maps their old coordinates with `ArchipelagoLayout.place` before
building a waystone, NPC, echo, mythical or creature. The meadow gate, cairn, sunrise camp,
reef float, Skyreach landing and high tor are built so the hints still point at physical places.
Cinder Descent notes and the three underground tiers keep their original coordinates.

## Public trend inputs

The island direction was checked against public reporting on open-world Roblox traversal and
short-form atmosphere, not a live TikTok/Reels feed audit. Sources and the exact applied
changes are in [`docs/trends.md`](trends.md). No copyrighted reference asset is used.

## Verification and limits

- 23/23 headless Luau specs pass, including `ArchipelagoLayout`, `Vehicles`, `WildsLayout`,
  `SkyLayout`, `Wildlife` and `LivingWorld`.
- Strict Luau analysis passes for `src/shared` and `tests`; Rojo builds the place with
  `Lighting.Technology = Future`. Server/client Luau cannot be type-checked outside Studio.
- The Python suite covers the v57 contract, and `maintain.py --check` covers feed/docs/counts.
- **Historical: v57.5 was place version 78.** The Open Cloud inspection returned `ok=true` with
  `BuildVersion 57`: eight island folders (seven land plus Skyreach), 9 docks, 10 outposts,
  432 Terrain water voxels at the harbor, a 3,980-stud world, 54/54 readable vein bars, 18 island
  veins, 197/197 positional sounds and six vehicle blueprints including the four-seat
  sail-bearing Tideferry. The new **original Tideferry mesh** loaded from asset
  `110614759292387` as 13 MeshParts at 8.40 × 11.01 × 15.82 studs, and the garage reported
  `TideferryMeshLoaded=true`; an assembly probe counted 13 parts and 13 welds, hid all 10
  primitive fallback names and found zero mesh collision. The v4 mesh faces LookVector (-Z),
  removes the seat-blocking back glass, raises the stern cargo rack and removes the bow-rail
  crossbar. Both seat-clearance checks pass. The primitive fallback is still in source. The meadow herd, three
  rock outcrops per island vein and one ground-detail folder per island are live; the ocean
  floor is four legal 1,990-stud tiles (reach 1990), and the Manta reports a 402-stud cruise
  lane with a shared AirControl contract and an 82-stud reboarding reach. The new
  coast check passed with 46 headland parts, 49 offshore skerries, 8 walkable beaches, lake
  water at Y −0.09, Skyreach radius 430, and both the reef boardwalk and glass dome present.
  The warm presentation check passed live (bloom 0.62/30/1.12, contrast 0.11, saturation 0.08,
  sun rays 0.08, depth of field 90, clouds 0.38/0.42); Mica walked 9.70 studs. The task is not
  a running server, so the live day/night loop was skipped.
- No Studio viewport or playtest backend exists on this Linux host. Island silhouettes, the
  waterfall, ferry handling, swimming and the night lighting are code/geometry-verified and
  boot-inspected, not visually played. The Tideferry preview render was inspected, but the
  mesh in motion, its framing around the four seats and its water handling were not. A
  server-side Open Cloud inspection proves boot and static counts, not how the islands or the
  ship look on a client.
- The headless Blender source, GLB, preview and upload metadata are in
  [`assets/original/tideferry/`](../projects/hidden-gems/assets/original/tideferry/). The
  reproducible asset command and the seven-point rule are in [`docs/modeling.md`](modeling.md).
