# Frontier, travel and wildlife (v54)

This page is the operator summary for build **54**. The pure numbers live in
`src/shared/Vehicles.luau`, `src/shared/WildsLayout.luau`, `src/shared/Wildlife.luau` and
`src/shared/SoundAssets.luau`. The authored hero/turnaround/exploded sheet is
`assets/specs/frontier.md`.

## The enlarged surface

The original 480 × 320 Wilds is now the southern half of a **960 × 720** continuous
frontier. Four ground panels leave a real **170 × 140-stud open basin** for
**Glasswater Deeps**; a Terrain water block fills the basin from Y −24 to Y 0.15, below the dock.
The route plan has **51 walkable trail rectangles** and **14 mesas**, and the pure
`WildsLayout.validate()` proof rejects disconnected branches or a mesa cutting a trail.

Nine named biomes:

1. Gateway Meadow
2. Whispering Pines
3. Sunken Lake
4. Redstone Canyon
5. Frost Ridge
6. Ashen Reach
7. Mossback Highlands
8. Glasswater Deeps
9. Skyreach

The main trail runs from the quarry's south arch to Z 620 without a teleport. A west
branch loops through Mossback, and an east spur reaches the Glasswater boardwalk. The
sky layer is at Y 80: three floating islands, a sky dock, two tested bridges and a paired
**Sky Lift** that moves the player between the ground pad at Z 580 and the dock. The high
island is air-only and reached by the Sky Manta, with a high-island landing/return pad; the
west and east islands have walkable bridges from the dock.

## Hero view

The hero view is the Glasswater boardwalk at `(250, 1, 604)` looking east: dock posts,
the open water surface at Y 0.15, reef arches at Y −12, the far basalt rim, and Skyreach
floating above at Y 80. The main trail must stay visible as the land route.

## Turnaround view

A 360° turn at the frontier hub shows Ashen Reach's basalt pillars north, the Mossback
standing stones west, the Glasswater dock and sub outpost east, and the quarry arch and
original five-biome network south.

## Exploded structural view

The ground is four panels around the basin; the reef is floor, four walls and a Terrain
water block; the sky is a stone dock, three grass islands and two bridges. The exact
footprints are pinned in [`assets/specs/frontier.md`](../projects/hidden-gems/assets/specs/frontier.md).

## Travel

| Route | Vehicle | Gate | Behaviour |
| --- | --- | --- | --- |
| Land | Dune Buggy | Lv 1 | Sprung wheels, 54 studs/s |
| Cave/hover | Glass Skiff | Lv 4 | Thruster hover, 44 studs/s |
| Heavy land | Core Rig | Lv 7 | Six wheels, 20 studs/s |
| Water | Glasswing Sub | Lv 5 | Holds Y −14 in the reef basin |
| Sky | Sky Manta | Lv 6 | Holds Y 103.5 above Skyreach's pines |

Vehicle assemblies are anchored to server network ownership, use `NoCollisionConstraint`
between chassis and wheels, and have a one-live-vehicle plus 3-second spawn gate. Engine
loops are positional cues (`EngineBuggy` … `EngineSky`) and pitch rises with throttle.
The sub and sky outposts are separate pads at the reef dock, the sky dock and the high
island so a player does not have to carry a flying machine through the quarry. A 24-stud boarding prompt on
each drive seat lets a player re-enter an unoccupied machine, including a Manta hovering
above the dock or a sky island. An empty Manta raycasts down and settles seven studs above
the local surface or water, so a deliberate exit is never a 180-second wait; vehicles are
also clamped to the 960 × 720 frontier.

## Wildlife and sound

Six deterministic species make **19 anchored creatures**: Meadow Hopper (4), Pine Stag
(2), Lake Glimmerfish (5), Reef Ray (3), Sky Ray (3) and Emberling (2). Motion is computed
by `Wildlife.orbit(species, index, time)`; the server only applies it and plays a timed
positional cue. No creature carries reward, collision or mining state.

The audio table now has **21 client-shipped cues**, all `rbxasset://sounds/…` (no uploaded
Audio assets). New groups: creature chirps and low calls, six biome bed cues (water lap,
forest birds, canyon wind, frost wind, sky wind and Cinder breath) with one anchor in every
one of the nine biomes, wingbeat, five engine loops, the one-shot Sky Lift and reef pulse. Creature calls
explicitly clear a reused cue's loop flag; engines and beds keep it.

## Verification and limits

- 18/18 headless Luau specs pass, including the new `SkyLayout`, `Wildlife`, `Vehicles`,
  `WildsLayout`, `Sfx` and `SoundAssets` checks.
- Strict Luau analysis and Rojo build; Selene's Roblox std does not load on this host (one metadata error), so it is not counted as a clean lint pass. It still reports 0 parse errors and 15 pre-existing warnings.
- The full Python suite covers the v54 contract, including 14 surface veins, 5 vehicles,
  nine biomes, wildlife wiring and audio cue names.
- No Roblox Studio, viewport or live server was available. The reef water, sky lift,
  vehicle handling, creature paths and engine mix are checked from code and pure maths,
  not visually played. No upload or live publish was performed.
