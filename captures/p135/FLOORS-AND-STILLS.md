# p135 - the two floors, the stills, and how much floor is reachable

Read-only, 12 Dec 2026. Survey in Studio Edit mode (Play streaming would hide parts); stills in Play.
No edit, no save, no publish. Play is off.

## 1. The two floors

Both "missing" floors are in fact there. The p134 finding was my probe error: the down-ray was 429
studs long from the top of the map and stopped at y -220, so every floor below that height was
invisible to it.

### W02, the lantern hall at y -235

| Question | Answer |
|----------|--------|
| Part under that height | **yes**: `Terrain` at **-238.2**, only **3.2 studs** below the reference level |
| Footprint | **1,065 of 1,147 columns** have that floor. **86,265 sq studs**, bounds **x -430 to -340, z -540 to -432** |
| Above it | **open sky**: no surface within 400 studs above |

One word: **present**. It is not a build fault and not a drop. The lamp hall floor is at -238 and
the walkable set now includes it, at 480 cells on the y -240 level.

### W03, the crystal fans at y -231

| Question | Answer |
|----------|--------|
| Part under that height | only the crystals themselves: `GlowCrystal` at -232.9 in 3 columns. Below them a `Floor` at **-250.0**, that is **14 studs** under the reference and 17 under the crystal tops |
| Footprint | **573 of 576 columns have nothing at that level**: about **46,413 sq studs**, bounds **x 190 to 260, z -470 to -400** |
| Above it | `L2_E` ceiling at **-194**, 36 studs up |

One word: **designed drop**. There is a real floor at -250 with the crystal fans hanging 14 to 17
studs above it, between that floor and a ceiling at -194. The fan level is a volume, not a room.

## 2. The stills

**The capture bug:** the old helper wrote its camera pose into `BETA` no matter which place it was
shooting, so W02 got no pose (empty sky) and W03 fired before its own pose was set. The new helper
takes the place id, installs the camera loop in that place, sets the pose there, checks that the
camera really is `Scriptable` at the requested point before the shot, and discards one frame after
each Play restart.

Each frame was checked twice: pixel statistics, then my own look.

| Still | Camera | Check | What it shows |
|-------|--------|-------|---------------|
| `w02-lantern.jpg` | (-390, -205, -466) to (-390, -242, -486) | mean 20/255, stdev 15.4, 277 colours | the lamp hall floor from above: a sloping rock floor, rocks, a bright rail edge. Dark, not sky |
| `w02-terrace.jpg` | (-424, -158, -470) to (-414, -172, -482) | mean 35/255, stdev 26.1, 595 colours | the terrace where the two creature spots sit: curved floor, the rail arc, the lantern and root cluster on the right |
| `w03-fans.jpg` | (225, -200, -434) to (225, -252, -434) | mean 265/765, stdev 18.9, 377 colours | the fan volume: rock ceiling band above, rock floor below, four yellow crystals floating in the gap |

W02 is very dark: mean brightness 20 to 35 of 255. The content is there; the lighting is not. That
is worth a separate look before a creature is put in that hall.

## 3. How much of the floor a player can reach on foot

Method: the same 6-stud walkable grid, linked into a graph (neighbour cells joined when the step is
6 studs and the height change is between -6 and +2 studs), flooded from the cell nearest the spawn.
This is a graph, not a walk: it does not know about jumps, rails, or the beta link that warps a
player between maps.

| Map | Walkable cells | Reachable on foot | Share |
|-----|----------------|-------------------|-------|
| **W02 Hollow Lanterns** | 4,400 (158,400 sq studs) | **26 cells (936 sq studs)** | **0.6%** |
| **W03 Lost Meridian** | 22,078 (794,808 sq studs) | **2,535 cells (91,260 sq studs)** | **11.5%** |

So almost nothing is on foot. The interior of each map is a separate level under the spawn pad, and
the map is entered through the beta link (a warp), not by walking.

**What it cannot reach, W02** (132 separate pieces; the six largest):

| Piece | Cells | Area | Bounds | Level |
|-------|-------|------|--------|-------|
| C1 | 1,732 | 62,352 sq studs | x -432 to -72, z -827 to -641 | y -38 |
| C2 | 728 | 26,208 | x 12 to 246, z -827 to -605 | y -164 |
| C3 | 443 | 15,948 | x -162 to 102, z -827 to -605 | y -108 |
| C4 | 251 | 9,036 | x 54 to 228, z -785 to -617 | y -230 |
| C5 | 221 | 7,956 | x -66 to 6, z -827 to -665 | y -55 |
| C6 | 189 | 6,804 | x -432 to -222, z -641 to -539 | y -108 |

**What it cannot reach, W03** (13 pieces; the six largest):

| Piece | Cells | Area | Bounds | Level |
|-------|-------|------|--------|-------|
| C1 | 6,327 | 227,772 sq studs | x -225 to 237, z -800 to -302 | y -64 |
| C2 | 6,240 | 224,640 | x -225 to 237, z -1298 to -824 | y -64 |
| C3 | 5,508 | 198,288 | x 273 to 675, z -800 to -320 | y -64 |
| C4 | 1,348 | 48,528 | x -135 to 135, z -1556 to -1304 | y -174 |
| C5 | 55 | 1,980 | x 243 to 267, z -620 to -560 | y -190 |
| C6 | 36 | 1,296 | x -33 to 33, z -818 to -806 | y -190 |

## Numbers that moved since p134

- W02 walkable floor: **158,400 sq studs** (p134 said 141,048). The p134 ray stopped at y -220 and
  missed every floor below it, including the lantern hall.
- W02 density: **10.1 parts per 1,000 sq studs** (p134 said 11.4). W03 stays **2.7**.
- The creature spot at the lantern hall can now be moved down onto the real floor at (-395, -238, -470),
  3 studs under the old reference level.

## Files

- `captures/p135/w02-lantern.jpg`
- `captures/p135/w02-terrace.jpg`
- `captures/p135/w03-fans.jpg`
