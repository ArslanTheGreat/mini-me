# Glasswater Archipelago — authored spec (v57)

Runtime: `src/server/Archipelago.luau`, `src/server/VehicleBay.luau`,
`src/server/Wildlife.luau`, `src/server/LivingWorld.luau`; pure data in
`src/shared/ArchipelagoLayout.luau`, `Vehicles.luau`, `Wildlife.luau` and
`SoundAssets.luau`. Everything is built from Roblox primitives or the existing CC0 KayKit
kit; no new upload is required.

## Hero view

The hero view is the **Glasswater Harbor** south pier at `(0, 1, 180)` looking south:
the quarry lighthouse on the right, the ferry float and three outpost pads at
`(22, 314)`, the first channel buoy at `(0, 384)`, the island silhouettes in the haze, and
the **Skyreach waterfall** falling 340 studs from Y 330 on the right. The harbor board and
the pier must frame the route; the ocean must read as open water to the horizon.

## Turnaround view

A 360° turn at the harbor must show four distinct layers:

- **north**: the quarry wall, the garage at `(-120, 0, 90)`, harbor path and lanterns;
- **east**: the harbor board, the sky lift at `(70, 0, 150)` and the meadow gate/cairn;
- **south**: the 140-stud pier, the ferry float, the lighthouse and the buoy line;
- **above**: Skyreach's observatory dome, the gold high tor and the waterfall column.

Each of the seven land islands must read as its own silhouette: meadow gate, pine shrine,
lake dock, red mesas, ice obelisk, ashen pillars and mossback colonnade. Scatter keeps a
72-stud clearance around each layout-owned content centre and the three hand-placed meadow
landmarks; the old connected-world build path is retired.

## Exploded structural view

| Layer | Footprint | Surface | Contents |
| --- | --- | --- | --- |
| Gateway Meadow | 860 diameter | Y 0 | gate, cairn, camp, sign, ring, flowers, 52 scattered props |
| Whispering Pines | 860 diameter | Y 0 | shrine, pines, rocks, 60 scattered props |
| Sunken Lake | 860 diameter | Y 0 | lake water, dock, islet, 40 scattered props |
| Redstone Canyon | 860 diameter | Y 0 | mesas, arch, posts, 42 scattered props |
| Frost Ridge | 860 diameter | Y 0 | pond, obelisk, ice spires, 38 scattered props |
| Ashen Reach | 860 diameter | Y 0 | pillars, fissures, crystals, 40 scattered props |
| Mossback Highlands | 860 diameter | Y 0 | colonnade, stones, pines, 44 scattered props |
| Glasswater ocean | 3,980 × 3,980 | Y −1.5 | Terrain water, Y −18 sea floor, reef, wreck, boardwalk, dome, 21 buoys |
| Skyreach | 860 diameter | Y 330 | observatory, high tor, pool, waterfall, shards, clouds |
| Docks/outposts | 9 piers, 10 pads | Y 0.6 / Y −0.6 | ferry, skiff, sub, sky spawn pads |

Seven-point numeric contract:

1. Seven islands at radius **430** on a **1,440** ring; hub radius **300**; Skyreach radius
   **430** at **Y 330**. The minimum land-to-land channel is **120 studs**.
2. Ocean **3,980 × 3,980**, surface **Y −1.5**, 16-stud Terrain water block (**3.96M voxels**),
   sea floor **Y −18**; hub top **Y −0.05**, land tops **Y 0**.
3. **Nine biomes**: seven land scenes mounted at content scale 1.3–2.2, Glasswater Deeps as
   the ocean/reef, Skyreach as the floating island. Content and Field Guide landmarks share
   one scale per biome.
4. **18 seams**: two per land island at radius 266, two reef at Y −16, two sky at Y 330.
5. **Six vehicles**: buggy (Lv 1), Tideferry (Lv 1, 4 seats, water), skiff (Lv 4), rig
   (Lv 7), sub (Lv 5, Y −14), Sky Manta (Lv 6, Y 402). Water vehicles spawn 38 studs off the
   outpost and hold the surface; bounds are ±1,770.
6. **9 docks**: 7 island piers + hub + sky landing; **10 outposts**: hub ferry/skiff/sub,
   7 island ferries, reef sub, sky Manta.
7. **Legacy placement** is server-side: `ArchipelagoLayout.place` maps the v54 coordinates to
   islands; Cinder Descent is unchanged; reef surface notes use Y 0.4; deep reef notes use
   Y −14; Skyreach notes use Y 330+1.

## Surface palette

| Element | Colour | Material |
| --- | --- | --- |
| Meadow grass | `100, 156, 92` | Grass |
| Pine forest | `42, 84, 62` | Grass |
| Sand shore | `196, 170, 118` | Sand |
| Ocean water | `54, 162, 184` | Terrain Water |
| Reef coral | `56, 154, 168` / `116, 244, 224` | Glass/Neon |
| Snow | `218, 231, 238` | Snow |
| Ashen basalt | `119, 77, 68` | Basalt |
| Sky grass | `118, 196, 126` | Grass |
| Harbor gold | `255, 205, 116` | Neon |

## Lighting

`Lighting.Technology = Future`; `Archipelago.presentation()` adds Bloom (0.62/30/1.12),
ColorCorrection (contrast 0.11, saturation 0.08, warm tint), SunRays (0.08/0.45),
DepthOfField (focus 90, radius 130, near 0.02, far 0.025) and low clouds (cover 0.38).
DayNight still owns clock time, brightness, fog, ambient and the Atmosphere curve.

## Limits

No Studio viewport or playtest backend is available in this workspace. The island shells,
ocean volume, dock clearance, ferry/water hold and legacy mapping are geometry- and
source-verified. A visual pass, swim test, four-seat multiplayer ferry and client framing are
still unproven until a Studio capture or a human playtest is available.
