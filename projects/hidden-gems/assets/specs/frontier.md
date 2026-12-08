# Frontier, travel and wildlife — authored spec (v54)

Runtime: `src/server/Wilds.luau`, `src/server/VehicleBay.luau`,
`src/server/Wildlife.luau`; pure data in `src/shared/WildsLayout.luau`,
`SkyLayout.luau`, `Vehicles.luau`, `Wildlife.luau` and `SoundAssets.luau`. Everything is built from
Roblox primitives or the existing CC0 KayKit kit; no new upload is required.

## Hero view

The hero view is the **Glasswater Deeps** boardwalk at `(250, 1, 604)` looking east across the
open basin: the boardwalk and posts in the foreground, the turquoise water surface at
Y 0.15, the reef arches at Y −12, the far basalt rim, and Skyreach floating above at Y 80.
The main trail must remain visible as the land route; the water must read as a hole in
the ground, not a blue decal over it.

## Turnaround view

A full 360° around the frontier hub must show four distinct silhouettes:

- north: the Ashen Reach basalt pillars, lava fissures and the Ember Gate at Z 500;
- west: the Mossback standing stones and the pine loop;
- east: the Glasswater dock, sub outpost and reef glow;
- south: the quarry's south arch and the original five-biome trail network.

## Exploded structural view

| Layer | Footprint | Surface | Contents |
| --- | --- | --- | --- |
| Ground panels | 960 × 720 | Y 0.05 top | West 740 × 720, east 50 × 720, north 170 × 540, south 170 × 40 |
| Glasswater basin | 170 × 140 | Y −24 floor; water to Y 0.15 | four walls, reef floor, dock, sub pad |
| Sky dock | 58 × 58 | Y 81 top | stone underside, two bridges, sky machine pad |
| Sky islands | 44 × 34, 48 × 38, 36 × 30 | tops Y 79.2/83.2/87.2 | grass tops, rock undersides, pines, high landing pad |
| Trail network | 51 rectangles | Y 0.32 | main 11 × 28-stud frontier segments plus land branches |

Seven-point numeric contract:

1. The surface is **960 × 720 studs**; the original quarry Wilds remains the southern
   480 × 320 half, and the main trail reaches **Z 620**.
2. The basin opening is **170 × 140 studs** with a **170 × 24.15 × 140** Terrain water
   volume (surface Y 0.15) and a **Y −24** reef floor.
3. **Nine biomes** and **fourteen surface veins** exist: six original, four land,
   two reef at Y −20 and two sky at Y 79.2–83.2, on the island grass.
4. **Five vehicles** cover land, hover, sub and air; unlock levels are **1, 4, 7, 5, 6**;
   the sub holds **Y −14**, the sky ferry **Y 103.5** (above the 101.2-stud tallest pine),
   and each has a server-pinned chassis.
5. **Six species / nineteen creatures** orbit deterministic centres; no creature has
   collision, reward or mining authority. The high island is air-only and reached by the
   Sky Manta; an empty Manta settles seven studs over the local surface or water, and a
   24-stud seat prompt plus the high-island return pad let the player leave and reboard.
   The other two islands have tested bridges with at least three studs of overlap.
6. **Twenty-one audio cues**, all `rbxasset://sounds/…`; five engine loops, four creature
   cues, six bed cues with one anchor in each of the nine biomes, one lift one-shot and
   the existing mining/UI set.
7. The route validators reject disconnected trails, mesa overlaps, broken sky bridges,
   floating pines, seam/canopy collisions and Manta clearance; the headless `WildsLayout`,
   `SkyLayout`, `Vehicles`, `Wildlife`, `Sfx` and `SoundAssets` specs pin the numbers.

## Surface palette

| Element | Colour | Material |
| --- | --- | --- |
| Ashen basalt | `119, 77, 68` | Basalt |
| Lava fissure | `255, 112, 58` | Neon |
| Mossback grass/pine | `42, 84, 62` | Grass |
| Reef water | `72, 188, 204` | Terrain Water |
| Reef coral | `56, 154, 168` / `116, 244, 224` | Glass/Neon |
| Sky grass | `118, 196, 126` | Grass |

## Limits

No Studio viewport or live server is available in this workspace. Water depth, vehicle
buoyancy/altitude hold, creature animation and the engine mix are code- and maths-verified,
not visually played. The place version remains 62 from v52 until a live publish is authorized.
