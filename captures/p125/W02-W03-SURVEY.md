# Hollow Lanterns (W02) and Lost Meridian (W03) - survey

Taken 12 Dec 2026 in **Play**, one window per place, through the hub bridge. Player `Mundane_Lion`,
viewport 2554 x 1192. Nothing was edited, nothing was saved, nothing was published.

Both places were measured with the same method, so the numbers compare:

- A 2.5-stud grid of vertical raycasts found every floor surface a player could stand on, with a
  check that there is at least 6 studs of air above it (that rejects the inside of stacked rock).
- "Walk floor" = cells joined to the spawn by steps of at most 2.6 studs up or down. This is the
  floor you can walk to and walk back from.
- "Dropping" = the same fill, but it may also drop up to 45 studs. The extra cells are floor a
  player can reach only by falling or jumping down.
- Fall risk = a walk-floor cell with a neighbouring column that has no floor within 8 studs.
  A **hole** = a walk-floor cell with no floor underfoot and 6 of 8 neighbours solid.

---

## Hollow Lanterns (W02) - place `107283362385679`

### Counts

- **Workspace children: 13 in Play.** Two are run-time only (the `Camera` and the player
  character), so the place itself holds **11** objects: `HG_HollowLanterns_Detail` (193 parts),
  `HG_HollowLanterns` (8), `HG_Hollow_Deep` (1,130), `HG_DeepHall_C` (112), `HG_BasinCrossing`
  (76), `HG_Signs` (35), `HG_Mushroom_Ore` (141), `HG_Beta_Link` (7), `HG_TravelDoors` (20),
  `Terrain`, `SpawnLocation`. This matches the 11 the owner counted.
- **Parts: 1,741** (BaseParts, Terrain not counted), 232 of them MeshParts.

### Size and floor

- **Extent:** x -510 to 312 (**822 studs**), y -310 to 169 (**479 studs**), z -889 to 38
  (**927 studs**).
- **Walk floor: 92,231 sq studs** over 7 levels between y +10.5 and y -65.3. Three shelves hold
  92% of it: y -24 (35,525), y -12 (29,362), y 0 (20,019). Small pockets: y -36 (2,544),
  y -48 (2,550), y -60 (2,300).
- **Floor reachable only by dropping: another 473,919 sq studs** - the deep hall floor at y -240
  (307,381, which includes the ice lake), the shelf at y -108 (112,738), the west shelf at y -276
  (60,525), plus the -60, -168, -228 and -300 bands.
- The place is a cave cut out of Terrain: a rock roof closes the top at y 156..162, and an
  `IceLake` closes the bottom at y -238.

### Rooms and zones (6)

1. **Arrival bowl** - spawn, the two travel doors, the sign board, lamp posts, y 0..2.
2. **Main hollow** - the wide bowl with the lantern fungi, black shards and the ColonnadeColumn
   stump, y -6..-24.
3. **Terrace descent** - `Ramp` / `Terrace` / `TerraceLamp` at x -76, y -133..-175.
4. **Basin crossing** - `BasinStep`, the wooden **haul deck** at y -22 and the bridge with lamp
   posts, the water basin at y -7.
5. **Shaft landing** - `ShaftLanding` y -24, `ShaftCore` y -28, spiral steps.
6. **Deep hall and colonnade** - y -238, `Monolith`, `ColonnadeColumn` at (-330, -228, -450),
   the ice lake floor.

### Spawn and arrival

- `SpawnLocation` at **(0, 1.5, 10)**; player at (0, 5.0, 10), feet at y 2.0.
- Travel pads: `ReturnPad` (0, 0.5, 14), `HG_Warp_W02_To_W03` (16, 3.2, -4),
  `HG_Warp_W02_To_W01` (0, 3.2, -26), `HG_Warp_W02_To_Town` (-16, 3.2, -4).

### Falling off

- **1,751 of 14,757 walk-floor cells (11.9%) sit at the edge of a drop of 8 studs or more.**
  The largest edges: (32, -384) 59 cells, (64, -96) 54, (-64, -64) 52, (0, -256), (0, -288) and
  (64, -256) 48 each, (-96, -416) 47.
- Every one of them drops onto another floor - the shelves at -108 or -168, or the ice lake at
  -238. **No edge opens into empty sky**, so a fall costs height and time, not the character.
- **Holes in the floor: 0.** No place on the walk floor leaves the floor missing underfoot.
- The deep hall at y -238 is not part of the walk floor: the fill reaches it only by dropping,
  so a player who goes down cannot walk back up to the arrival bowl.

### 6 ore seam spots

| # | Coordinates | Why it fits the place | Inside the floor |
|---|---|---|---|
| 1 | **0, 0, -80** | First open floor south of the arrival gate; 41 studs from the nearest lamp, clear of the shards | Yes, walk floor, y -0.2 Terrain |
| 2 | **0, -6.1, -160** | Centre of the main hollow, under the fungus silhouettes, 12 studs from a lamp glow | Yes, walk floor |
| 3 | **-100, -22.4, -300** | Foot of the big pink lantern fungus - the map's own light; 19 studs | Yes, walk floor |
| 4 | **46, -7.0, -398** | On the `BasinStep` rim of the water basin, beside the haul deck; 23 studs | Yes, walk floor |
| 5 | **-40, -24.0, -460** | `ShaftLanding` at the foot of the spiral steps; 66 studs (dim) | Yes, walk floor |
| 6 | **-250, -238, -520** | Deep colonnade floor beside `ColonnadeColumn`; 99 studs (very dark) | Yes, but reached only by dropping |

### 3 arrival points

| # | Coordinates | Why | Inside the floor |
|---|---|---|---|
| 1 | **0, 0.5, 14** | The existing `ReturnPad`; flat, 10 studs from light | Yes |
| 2 | **60, -6.0, -120** | East shelf of the main hollow, 27 studs from a lamp, 9 studs of headroom | Yes, walk floor |
| 3 | **46, -7.0, -398** | Basin crossing landing, where the descent from the shaft meets the water | Yes, walk floor |

---

## Lost Meridian (W03) - place `86033568702773`

### Counts

- **Workspace children: 18 in Play.** Two are run-time only (the `Camera` and the player
  character), so the place itself holds **16** objects: `HG_LostMeridian` (495 parts),
  `HG_DeepCaverns` (683), `HG_CavernLights` (154), `HG_OreNodes` (144), `HG_Signs` (36),
  `HG_CavernShell` (132), `HG_Geodes` (84), `HG_GeodeTrails` (12), `HG_DarkLamps` (24),
  `HG_Beta_Link` (7), `HG_TravelDoors` (20), `Terrain`, `SpawnLocation`, and the three
  `HG_Warp_W03_To_*` parts. This matches the 16 the owner counted.
- **Parts: 1,813** (BaseParts), with **1,054 of them Sandstone**.

### Size and floor

- **Extent:** x -235 to 745 (**980 studs**), y -336 to 74 (**410 studs**), z -1,125 to 59
  (**1,184 studs**).
- **Walk floor: 151,694 sq studs** over 4 levels between y +4.6 and y -41.8. The terrace and the
  avenue hold 129,188 of it at y 0; the two arrival steps add 8,344 at y -24 and 7,750 at -36.
- **Floor reachable only by dropping: another 567,418 sq studs** - the great hall floor at y -252
  (422,062), the gallery decks at -132 (57,194) and -192 (53,562), the chasm floor at -324
  (27,006), plus the -228, -240 and -288 bands.
- The built shell has a roof at y 60..72; the avenue runs at y -30, the gallery decks at -130 and
  -190, the great hall floor at -250 with 3 studs of `FloodWater` on it (water top -247), and the
  `ChasmFloor` at -330.

### Rooms and zones (6)

1. **Arrival terrace** - sun-disc paving, the two dark gate pillars, the three travel pads, y 1.
2. **Avenue** - y -30, roughly 25-30 studs wide, square black columns with capitals, the
   `MeridianRing` sun disc at (0, -8.8, -197).
3. **Gallery and shaft** - around x 170, z -700..-760: `GalleryCol` at y -132, decks at -130,
   -190 and -250, `TurnLantern` at (170, -101, -707).
4. **Great hall** - y -250, flooded 3 studs, colonnades and the far stair landing.
5. **Chasm** - x 460..580, z -370..-730, floor at y -330.
6. **Geode rooms** - `HG_Geodes` (84 parts) and `HG_GeodeTrails` (12), crystal fans on dark rock.

### Spawn and arrival

- `SpawnLocation` at **(0, 0.6, 10)**; player at (0, 4.1, 10), feet at y 1.1 on `ReturnPad`.
- Travel pads: `HG_Warp_W03_To_Town` (0, 1.6, 14), `HG_Warp_W03_To_W01` (0, 1.5, -13.5),
  `HG_Warp_W03_To_W02` (39, 1.5, -8.5), ringed by 8 `RimWarpRing` parts at y 1.1.

### Falling off

- **1,220 walk-floor cells sit at the edge of a drop of 8 studs or more.** The largest:
  (-64, -256) 91 cells, (32, -256) 90, (64, -96) 87, (-64, -128) 85, (-96, -128) 82.
- These are the open sides of the raised avenue: a player who steps off the paving falls to the
  gallery decks or the great hall floor at -250. **No edge opens into empty sky.**
- **Holes in the floor: 0.** The chasm is bounded by rock, not by a break in the walk floor.
- The great hall is 220 studs below the avenue and is not part of the walk floor, so a fall there
  cannot be walked back up without the stair in the gallery shaft.

### 6 ore seam spots

| # | Coordinates | Why it fits the place | Inside the floor |
|---|---|---|---|
| 1 | **0, -30, -160** | Avenue paving beside the `FallenSlab`, 24 studs from a lantern | Yes, walk floor |
| 2 | **0, -26, -200** | The raised `DaisTop` under the `MeridianRing` sun disc at (0, -8.8, -197); 15 studs from light | Yes, walk floor |
| 3 | **170, -127, -740** | L3 gallery deck under the `TurnLantern` at (170, -101, -707); 61 studs | Yes, deck floor |
| 4 | **170, -190, -740** | L2 deck one level below the gallery, dry and out of the flood | Yes, deck floor |
| 5 | **-56, -250, -1000** | Far end of the great hall by `BrokenStump` at (-56, -201, -1068); 182 studs (dark), base sits in 3 studs of water | Yes, hall floor |
| 6 | **480, -330, -600** | `ChasmFloor` under the gallery bridges; 188 studs (dark) | Yes, chasm floor |

### 3 arrival points

| # | Coordinates | Why | Inside the floor |
|---|---|---|---|
| 1 | **0, 1.1, 14** | The existing `ReturnPad`; flat, 11 studs from light | Yes |
| 2 | **0, -30, -129** | North end of the avenue on `Paving`, lit, 9 studs of headroom | Yes, walk floor |
| 3 | **170, -127, -700** | Gallery landing under the turn lanterns, at the head of the shaft | Yes, deck floor |

---

## Does each place read as itself?

**Hollow Lanterns: yes, and it is not a copy of anything else.** It is a blue-black rock cave
(Slate 781 parts, Rock 268) with a warm tan dirt floor, pink-magenta lantern fungus that is the
only self-lit thing, near-black jagged shards, a wooden haul deck with lamp posts, a still water
basin and an ice lake at the bottom. Height comes from shelves cut into the rock, not from built
storeys.

**Lost Meridian: yes, and it is the other half of the pair, not a copy.** It is a built sandstone
hall (Sandstone 1,054 of 1,813 parts) with square black columns, flat lintels, spoked sun discs,
crystal fans in yellow, blue, violet and orange, cube lamps on black posts, a flooded great hall
at -250 and a chasm at -330. It is tight and architectural where W02 is open and natural.

The two share only the travel kit (`HG_TravelDoors`, `HG_Beta_Link`) and the sign board format.
Their palettes, shapes and vertical structure have nothing in common beyond that. A player would
not mistake one for the other.

## What this survey cannot say

- The numbers come from ray casts on a 2.5-stud grid, not from walking the whole map with a
  character. A stair tread narrower than 2.5 studs can be missed, which is why the deep levels
  read as "reached only by dropping".
- The maps are dark by design. "Distance to light" is the distance to the nearest `Neon` part,
  not a light measurement.
- No night or day variant was tested; the places have no outdoor light.
