# p134 - ground for creatures and ore, W02 and W03

Read-only survey, 12 Dec 2026. Measured in Studio Edit mode (no Play), because Play streams parts
away and would under-count both the area and the parts. No edit, no save, no publish.

**Method.** A 6-stud grid over each map. A cell counts as walkable floor when a down-ray hits a
surface with an up normal, the surface is below the surface terrain (W02 y < 100, W03 y < 50), and
the headroom above it is 7 studs or more. Area = cells x 36 square studs. A wall is a horizontal
ray, 5 studs long, that hits a face with a near-vertical normal. Seam distance is to the nearest
existing ore node in the same map.

## 3. Map budget, first, because it changes how the rest reads

| Map | Parts | Walkable cells | Walkable floor | Parts per 1,000 sq studs |
|-----|-------|----------------|----------------|--------------------------|
| **W02 Hollow Lanterns** | 1,602 | 3,918 | **141,048 sq studs** | **11.4** |
| **W03 Lost Meridian** | 2,146 | 22,033 | **793,188 sq studs** | **2.7** |

W02 is **4.2 times heavier** per square stud. W03 is a big, sparse map: 17,928 of its cells sit on
one level at y -80. W02 is small and dense: its floor is split over eight levels from y -40 to -220.

## 1. Creature homes

The four requested places, with the nearest clean floor that passed every rule. Floor is the name of
the part under the feet. Headroom 99 means no ceiling within 9 studs.

| Map | Place | Coordinates | Floor | Headroom | Seam | Spawn | What is around it |
|-----|-------|-------------|-------|----------|------|-------|-------------------|
| W02 | under the lanterns, among the pillars | **(-420.0, -170.0, -461.0)** | `Rail` | open | 25 | 631 | terrace rail above the lantern floor; pillars and roots below and to the east |
| W02 | on the timber deck | **(-414.0, -170.0, -485.0)** | `Rail` | open | 31 | 645 | same terrace, 24 studs on; rail 3 studs to the side, boards below |
| W03 | on the avenue | **(-99.0, -2.4, -98.0)** | `Terrain` | open | 116 | 147 | open ground of the avenue, no wall within 5 studs |
| W03 | among the crystal fans | **(225.0, -64.0, -434.0)** | `Ceiling` | open | 285 | 498 | **not usable**: this is the top of a ceiling, the fan floor at y -231 has no walkable cell |

Two things the probe found that change the brief:

- **The lantern floor at y -235 is not walkable.** There is no floor cell within 70 studs of
  (-395, -462) at that level. The nearest clean ground is the terrace at y -170.
- **The two W02 spots are 24 studs apart**, because that terrace is the only clean ground near the
  lanterns. If two creatures must be further apart, the second needs a floor built for it.

## 2. Ore nodes, six per map, 40 studs apart

Every pick is a walkable cell with a wall within 5 studs, so a node can sit in that wall at the
player's chest height. Minimum distance between picks in each map is the first pair in the list.

### W02, six picks

| # | Coordinates | Wall | Floor under it | Seam |
|---|-------------|------|----------------|------|
| 1 | **204.0, -219.4, -641.0** | `Terrace` | `Ramp` | 40 |
| 2 | **150.0, -202.0, -707.0** | `Monolith` | `Monolith` | 60 |
| 3 | **114.0, -173.0, -791.0** | `Rail` | `Terrace` | 142 |
| 4 | **18.0, -173.0, -659.0** | `Terrace` | `Terrace` | 187 |
| 5 | **-426.0, -173.0, -365.0** | `Terrace` | `Terrace` | 100 |
| 6 | **210.0, -108.0, -815.0** | `Rail` | `Terrace` | 134 |

Closest pair is 1 and 2 at 85 studs. The six cover x -426 to 210 and z -365 to -815, and three
floor levels (-219, -202, -173, -108).

**Keep / retire, W02's five mushroom nodes:**

- Keep `HG_Mushroom_01` (-215, -19, -361): its own level near the north entrance, not covered by the six.
- Keep `HG_Mushroom_03` (-395, -238, -460): the lantern terrace anchor, and the only node that seeds a creature spot.
- Retire `HG_Mushroom_02` (204, -235, -681): 43 studs from pick 1, duplicates it.
- Retire `HG_Mushroom_04` (31, -238, -297): open floor between terraces, no wall within 5.
- Retire `HG_Mushroom_05` (-81, -106, -403): no wall, mid-level platform, and pick 4 covers that band.

The ten `HG_Ore_Deep` nodes are underground and outside this brief; they stay.

### W03, six picks

| # | Coordinates | Wall | Floor under it | Seam | Confidence |
|---|-------------|------|----------------|------|------------|
| 1 | **-99.0, -2.7, -236.0** | `CornerRock` | `Terrain` | 29 | good |
| 2 | **81.0, -2.5, -272.0** | `CornerRock` | `Terrain` | 81 | good |
| 3 | **-45.0, -2.0, -266.0** | `WallN` | `Terrain` | 42 | good |
| 4 | **21.0, -2.0, -266.0** | `WallN` | `Terrain` | 67 | good |
| 5 | **3.0, -174.0, -1304.0** | `WallN_Header` | `StairCeiling` | 220 | **floor is a roof: needs a floor check** |
| 6 | **15.0, -91.0, -314.0** | `ShaftE` | `PassRoof` | 108 | **floor is a roof: needs a floor check** |

Closest pair is 3 and 4 at 66 studs. Four picks are solid and sit on the north avenue ground. W03
has only 85 wall candidates in the whole map and most of them are roof edges, so picks 5 and 6 are
the best of a thin set and should be checked before a node goes in.

**Keep / retire, W03's eight geode nodes:**

- Keep `HG_Geode_01` (-70, 6, -232) and `HG_Geode_08` (47, -28, -84): the two ends of the north ground.
- Keep `HG_Geode_03` (-170, -249, -900): it is the only node in the south half.
- Retire `HG_Geode_02` (76, 6, -191): 45 studs from keep 01, same pocket.
- Retire `HG_Geode_05` (33, -30, -195), `HG_Geode_06` (-32, -28, -192) and `HG_Geode_07` (-16, -28, -211):
  the three stand within 25 studs of each other.
- Retire `HG_Geode_04` (-99, -288, -1499): isolated far south, 215 studs from anything, and below the
  walkable floor area.

## What this could not do

- **The stills failed.** The camera at (-420, -166, -461) came back empty sky, and the W03 shot was
  taken before the camera moved into W03, so it shows the BETA mine. No usable still is in this
  folder; `w02-spot.jpg` and `w03-spot.jpg` are kept only as the failed attempts.
- Walkability is a ray test, not a path test: a cell can pass and still need a 2-stud step to reach.
- W03's 17,928 cells at y -80 are one big cave floor; I did not split it into rooms.
- The roof-level wall candidates mean W03's cave walls are mostly above head height in that level,
  which is why so few ore picks survive there.
