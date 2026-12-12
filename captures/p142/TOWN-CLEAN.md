# The town clean-up: what was found, what changed

Pass 142, 12 Dec 2026, BETA only. Measured in Play at the server, fixed in Edit, **saved** at 23:39 as
Roblox version 364 with the snapshot gate passed. Nothing was published.

The owner's list: floating parts, floating trees, NPCs, buildings, floor glitches, textures,
invisible walls.

## Counts, before and after

| # | category | found | fixed | left |
| --- | --- | ---: | ---: | ---: |
| 1 | floating parts | 35 models flagged | 0 moved (0 are true floor props) | 0 floor props |
| 2 | floating trees | 1 | 1 seated, saved | 0 |
| 3 | NPCs off the floor | 9 people, 8 up to **3.00** | `People.luau` measured-floor fix | 8 until the rebuild |
| 4 | buildings | 2 with seams | 0 | 2 |
| 5 | floor glitches | 7,184 coplanar slab pairs | 0 | 7,184 |
| 6 | textures | 0 empty | 0 | 0 |
| 7 | invisible walls | 20 in the place (29 at runtime) | 20 colliders off, saved | 0 in the place |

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

**True floating floor props in the town: 0.** A first crude seating pass moved 18 models down,
including the gate ivy and five mine seams; that pass was thrown away by stopping Play, and the place
was then fixed by hand only where a move is clearly right.

### 2. Floating trees

One `Tree` model had its lowest part at **26.11** with the ground at **12.03**: a crown 14 studs up
with no trunk under it. It is now seated on the ground and saved. The place holds 11 `Tree` models;
1 was floating, 0 are now.

### 3. NPCs

Nine `Person_*` models stand in `TownFolk`. Eight had their lowest foot **1.9 to 3.0 studs above the
floor**; `Person_walker_one` was right at 0.23.

Why: `People.place` puts the feet on the **home point** in the dress table, and those points sit up to
3 studs above the street. The one pair 3.7 studs apart is the shop queue, which is meant to be close.

The fix is in `People.luau`: `place` now raycasts the floor under the home point and puts the feet on
that, ignoring a hit more than 4 studs away. People are built at runtime, so this one needs the
**rebuild** to show in the place. In Play the People loop still re-places each person from the old
home point every frame, so the gap of 3.00 was still measured after the live move.

### 4. Buildings

Two models have parts that do not meet, with a 0.05 to 0.6 stud gap between a wall and its neighbour:

- `Shift House`: 6 seams over 35 parts.
- `HG_CuttingHouse`: 5 seams over 12 parts, and it floats **1.70** above the ground.

Not fixed. Moving a wall needs the building's own numbers; a wrong move opens a bigger hole.

### 5. Floor glitches

3,315 groups of large flat parts share a top height, and **7,184 pairs of them overlap in plan**. That
is the z-fighting risk. The number measures coplanar slabs, not visible flicker: most pairs are a
floor and a patch that are meant to overlap. Not fixed, because a wrong 0.02 nudge can open a gap a
player falls through.

### 6. Textures

No decal or texture has an empty id. 244 of 245 MeshParts have **no** `SurfaceAppearance`; they take
their look from part colour and material, which is the house style, not a missing texture.
**Nothing to fix.**

### 7. Invisible walls

20 parts in the saved place are see-through (transparency 0.9 or more) and still blocked a player:
`SpawnLocation`, `D2_DelversRow.TowerCap1-3`, `TownSign_DESCENTGATE`, `MuseumDome` and 16 more. All
20 had `CanCollide` turned off in Edit and saved. Nine more appear only while the game runs, inside
the travel doors and portals; they were counted in Play (29) and were not changed.

## The save

- `place_snapshot.py take before` at 23:39:39, `save` at 23:39 (version 364), `take after` at 23:39:54.
- Diff: 530 parts either side, **0 added, 0 removed, 0 moved, 0 resized**.
- `gate`: **SAVE ACK**, held by BUFFY. The lock is free again.
- The sample is every 25th part of the place (21,174 parts), not all of them: the bridge stops at
  100 KB a call, so a full dump is 27 calls. Two parts share a full name (`Billboards.Billboard.Part`),
  so duplicate paths were given a `#2` suffix offline before the diff.
- The window went back into Play before the Edit re-check, so the 20 colliders and the tree were
  counted before the save, and the gate proves the save changed none of the 530 sampled parts.

## Stills

- `captures/p142/town-wide-1.jpg` — the town from 55 studs up over the square.
- `captures/p142/npc-feet-1.jpg` — two NPCs at the shop, feet off the pale floor: the worst category.

## Not proved

- The NPC feet fix is not in the place: it needs the rebuild.
- The buildings and the floor were counted but not fixed.
- Only one player was in the session.
