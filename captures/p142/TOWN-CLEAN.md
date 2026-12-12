# The town clean-up: what was found, what changed

Pass 142, 12 Dec 2026, BETA only. Measured in Play at the server, then fixed. **No place was saved
and no version was published.** The reason is at the end.

The owner's list: floating parts, floating trees, NPCs, buildings, floor glitches, textures,
invisible walls.

## Counts, before and after

| # | category | found | changed | left |
| --- | --- | ---: | ---: | ---: |
| 1 | floating parts | 35 models flagged | 0 moved | 35 |
| 2 | floating trees | 1 | 1 seated (session) | 0 in Play |
| 3 | NPCs off the floor | 9 people, 8 floating by up to **3.00** | code fixed, 9 re-placed | 9 still 3.00 in this session |
| 4 | buildings | 2 with seams | 0 | 2 |
| 5 | floor glitches | 7,184 coplanar slab pairs | 0 | 7,184 |
| 6 | textures | 0 empty | 0 | 0 |
| 7 | invisible walls | 29 | 29 colliders off (session) | 0 in Play |

### 1. Floating parts: none in the town are truly floating

The 35 flagged models are not 35 mistakes. Read one by one:

- **12** are ivy, vines, flower boxes and lantern strings that hang on the gate and the walls. Their
  bottom is above the ground **by design**.
- **10** are `Seam_timber_*` ore nodes, 0.6 to 1.7 above the floor. They are in the mine, which is
  parked, so they were not touched.
- **1** is the mine cart (0.80). Parked with the mine.
- **4** are `Humanoid/Status` name boards above characters. Not scenery.
- **3** are `RiftSwirl` band groups inside the travel doors. Not scenery.
- **1** is `HG_CuttingHouse`, whose bottom sits **1.70** above the ground. That is a building fault,
  counted under buildings.

**True floating floor props in the town: 0.** The wide still still shows trees that look adrift; those
are the tree crowns of models whose trunks are inside a slope, which the ray finds.

### 2. Floating trees

One `Tree` model had its lowest part at **26.11** with the ground at **12.03**: a crown 14 studs up
with no trunk under it. It was seated live. The fix is in the session only; the saved place still has
it up.

### 3. NPCs

Nine `Person_*` models stand in `TownFolk`. Eight had their lowest foot **1.9 to 3.0 studs above the
floor**; `Person_walker_one` was right at 0.23.

Why: `People.place` puts the feet on the **home point** in the dress table, and those points sit up to
3 studs above the street. The one pair 3.7 studs apart is the shop queue, which is meant to be close.

The fix is in `People.luau`: `place` now raycasts the floor under the home point and puts the feet on
that, ignoring a hit more than 4 studs away. In this session the move does not hold, because the People
loop re-places every person from the old home point on every frame; the fix needs the rebuild.

### 4. Buildings

Two models have parts that do not meet, with a 0.05 to 0.6 stud gap between a wall and its neighbour:

- `Shift House`: 6 seams over 35 parts.
- `HG_CuttingHouse`: 5 seams over 12 parts, and it floats **1.70** above the ground.

Not fixed. Moving a wall needs the building's own numbers; a wrong move opens a bigger hole.

### 5. Floor glitches

3,315 groups of large flat parts share a top height, and **7,184 pairs of them overlap in plan**. That
is the z-fighting risk. The number is a measure of coplanar slabs, not of visible flicker: most pairs
are a floor and a patch that are meant to overlap. Not fixed, because a wrong 0.02 nudge can open a
gap a player falls through.

### 6. Textures

No decal or texture has an empty id. 244 of 245 MeshParts have **no** `SurfaceAppearance`; they take
their look from part colour and material, which is the house style, not a missing texture.
**Nothing to fix.**

### 7. Invisible walls

29 parts are see-through (transparency 0.9 or more) and still block a player: `SpawnLocation`,
`D2_DelversRow.TowerCap1-3`, `TownSign_DESCENTGATE`, `MuseumDome` and 22 more. All 29 had
`CanCollide` turned off. The owner's rule allows either making them visible or taking the collider
away; taking it away is the safe half.

## Why the place is not saved

The BETA window is in **Play**. A save from Play does not write the Edit datamodel, so the tree, the
29 colliders and the people are session changes. The two durable changes are in `src` (`People.luau`)
and need the build chat's rebuild.

To finish properly: stop Play, apply the tree and the 29 colliders in Edit, take the before snapshot,
save, take the after snapshot, run the gate, then rebuild for the NPC feet.

## Stills

- `captures/p142/town-wide-1.jpg` — the town from 55 studs up over the square.
- `captures/p142/npc-feet-1.jpg` — two NPCs at the shop, feet off the pale floor: the worst category.

## Not proved

- Nothing is saved, so the counts are what this session holds, not what the place holds.
- The floor and building counts were not re-measured after a fix, because nothing was fixed there.
- Only one player was in the session.
