# p139 - ore, creatures and props on Hollow Lanterns (W02) and Lost Meridian (W03)

Placed in the two open Studio windows on 12 Dec 2026: W02 place `107283362385679`, W03 place
`86033568702773`. **Nothing was saved and no place version was published.** `src` was not touched.

## Where the numbers came from

`plans/maps-w02-w03.md` and `plans/maps-gems-creatures-doors.md` **do not exist in the repo.** The
survey and target numbers are in three other files, and these were read instead:

- `MAPS-W02-W03.md` - the two feel briefs, written from the 10 stills in `captures/p122/`.
- `docs/W02-W03-INVENTORY.md` - the read-only inventory of both places.
- `captures/p125/W02-W03-SURVEY.md` - both places measured in Play: floor, zones, seam spots.
- `BOARD-BUFFY.md` 19:15 - the reach numbers: **0.6% of W02 and 11.5% of W03** are walkable from spawn.

This pass measured the walk again, in Play, with a 2.5-stud grid and a flood fill that steps up or
down at most 2.6 studs in 8 directions. It recorded the walk from the spawn pad out to its farthest
point, so every object below sits on floor that walk reaches.

| | Hollow Lanterns W02 | Lost Meridian W03 |
|---|---|---|
| Walk found from spawn | 150,000 sq studs (24,000-cell cap reached) | 150,000 sq studs (cap reached) |
| Longest walk | **1,097 studs**, from (0, 1.5, 10) down to (57.5, -108.3, -375) | **445 studs**, from (0, 0.6, 10) round to (-210, -2.3, -155) |
| Levels on the walk | +2 down to -108 (a spiral descent) | +1 down to -2.5 (one terrace ring) |

**This walk is wider than the board's 0.6%.** The board's fill counted the floor you can stand on
from spawn (936 sq studs). Mine followed ramps and spiral steps down, so it reached the -108 shelf
in W02 and the whole terrace rim in W03. The difference is the step rule, not new geometry: the
board's number stands as their number, and mine is the one used to place these objects.

## 1. Ore: six nodes per map, grade I to V

Every node is a copy of the BETA seam structure: a `Model` holding `Rock`, a `Crystal`, the three
hidden state models `State1_Chips` (Chip1-4, PaleScar), `State2_Bite` (BiteInner, CutFace1-6) and
`State3_Face` (BreakFace, BreakEdge1-3), then `Rubble`, `Chunk` and a `Trigger` part. Each node
carries these attributes:

`Grade` = the letter, `GradeNumber` = 1 to 5, `DamageStage` = 0, `Stage` = 0, `StageName` = "Whole",
`Hits` = 3 (the `ORE-DROPS.md` break rule), `SeamTier` = "stone".

No node uses a word for a grade. The letter is the only grade value on these six per map.

### Hollow Lanterns W02 - `Workspace.HG_Ore_W02`

| node | grade | ground point (x, y, z) | stands on | walk from spawn |
|---|---|---|---|---|
| `HG_Ore_W02_01` | **I** | -2.3, 2.3, -42.6 | Terrain | 45 studs |
| `HG_Ore_W02_02` | **II** | -2.3, -6.0, -124.9 | Terrain | 135 studs |
| `HG_Ore_W02_03` | **II** | -17.4, -6.0, -240.2 | Terrain | 250 studs |
| `HG_Ore_W02_04` | **III** | -42.3, -22.2, -320.0 | Terrain | 350 studs |
| `HG_Ore_W02_05` | **IV** | 10.1, -25.5, -417.6 | Haul deck | 470 studs |
| `HG_Ore_W02_06` | **V** | 5.1, -62.1, -489.8 | SpiralStep | 700 studs |

### Lost Meridian W03 - `Workspace.HG_Ore_W03`

| node | grade | ground point (x, y, z) | stands on | walk from spawn |
|---|---|---|---|---|
| `HG_Ore_W03_01` | **I** | 40.2, 1.0, -15.1 | RimWalk | 45 studs |
| `HG_Ore_W03_02` | **II** | 42.6, -2.0, 12.6 | Terrain | 105 studs |
| `HG_Ore_W03_03` | **II** | -120.0, -2.0, 10.0 | Terrain | 240 studs |
| `HG_Ore_W03_04` | **III** | -99.8, -2.4, -45.0 | Terrain | 290 studs |
| `HG_Ore_W03_05` | **IV** | -159.8, -2.1, -105.1 | Terrain | 370 studs |
| `HG_Ore_W03_06` | **V** | -209.9, -2.3, -154.9 | Terrain | 440 studs |

**Sight from spawn.** A ray from the spawn eye to each node, every time: **one node per map is in
sight of the spawn, and it is node 1.** Nodes 2 to 6 are occluded on both maps, so no two nodes can
be seen together from the spawn. Node 3 on W03 first went onto a parapet where it could be seen
beside node 1; it was moved to (-120, -2, 10) and is now hidden.

**Grounding.** Each node's rock is sunk 0.5 studs into its floor; every node sits on a real surface
and none floats.

## 2. Creatures: the four kinds, one of each per map

One `Body`, one `Head`, a `Crest`, two `Eye` parts and legs, per BETA's four kinds and BETA's own
palette from `CreatureSkin.luau` (beetle stone/rust/warm, moth stone/brass/warm, crab rust/stone/cold,
bat shadow/copper/cold). Each carries `Kind` and `MaxHP` = 40, so the existing skin and shell passes
will dress them when the game code reaches these places.

All four stand on the route between the spawn and the ore, and each faces back up the walk at the
player who arrives.

### W02 - `Workspace.HG_Creature_W02`

| creature | kind | ground point | where on the walk |
|---|---|---|---|
| `HG_Creature_W02_01_beetle` | beetle | 0.0, 2.0, -20.4 | on the first 20 studs, before node 1 |
| `HG_Creature_W02_02_moth` | moth | -2.5, -3.0, -94.6 | hovering 0.5 studs up, before node 2 |
| `HG_Creature_W02_03_crab` | crab | -25.0, -6.0, -247.2 | beside node 3 |
| `HG_Creature_W02_04_bat` | bat | -34.9, -22.2, -327.1 | beside node 4 |

### W03 - `Workspace.HG_Creature_W03`

| creature | kind | ground point | where on the walk |
|---|---|---|---|
| `HG_Creature_W03_01_beetle` | beetle | 31.8, 1.0, 2.4 | on the rim, before node 1 |
| `HG_Creature_W03_02_moth` | moth | 45.6, -2.0, 5.0 | hovering 0.5 studs up, past node 1 |
| `HG_Creature_W03_03_crab` | crab | -16.2, 1.1, 23.8 | on the terrace, before node 3 |
| `HG_Creature_W03_04_bat` | bat | -117.2, -2.4, -62.3 | beside node 4 |

## 3. Props: the walk from spawn to node 1

Eleven props per map: rocks, dead trees, and lantern posts. The lantern lamp colour is the map's
own: **green-teal (38, 214, 170) on W02, blue-violet (124, 96, 236) on W03.** Each lamp is a Neon
part with its own `PointLight`, so it lights the ground under it.

### W02 - `Workspace.HG_Props_W02`

| prop | type | ground point |
|---|---|---|
| `HG_Prop_W02_DeadTree_01` | dead tree | 0.2, 1.8, -11.8 |
| `HG_Prop_W02_Rock_04` | rock | 6.1, 2.0, -16.2 |
| `HG_Prop_W02_Rock_02` | rock | -2.2, 1.9, -25.2 |
| `HG_Prop_W02_DeadTree_05` | dead tree | -6.9, 1.8, -29.5 |
| `HG_Prop_W02_LanternPost_06` | lantern post (green-teal) | 6.5, 2.2, -38.0 |
| `HG_Prop_W02_LanternPost_03` | lantern post (green-teal) | -2.0, 1.0, -60.0 |
| `HG_Prop_W02_Rock_07` | rock | -2.2, -0.5, -80.0 |
| `HG_Prop_W02_DeadTree_08` | dead tree | -2.4, -5.1, -104.7 |
| `HG_Prop_W02_Rock_10` | rock | -6.1, -6.1, -118.2 |
| `HG_Prop_W02_DeadTree_11` | dead tree | 7.1, -6.0, -131.6 |
| `HG_Prop_W02_LanternPost_09` | lantern post (green-teal) | -2.0, -6.0, -140.0 |

### W03 - `Workspace.HG_Props_W03`

| prop | type | ground point |
|---|---|---|
| `HG_Prop_W03_DeadTree_01` | dead tree | 15.2, 1.0, 7.6 |
| `HG_Prop_W03_Rock_04` | rock | 22.3, 1.1, 0.0 |
| `HG_Prop_W03_Rock_02` | rock | 32.7, 1.0, -7.8 |
| `HG_Prop_W03_DeadTree_05` | dead tree | 38.2, 1.0, -10.5 |
| `HG_Prop_W03_LanternPost_06` | lantern post (blue-violet) | 18.0, 1.0, 20.0 |
| `HG_Prop_W03_LanternPost_09` | lantern post (blue-violet) | -24.0, 1.0, 22.0 |
| `HG_Prop_W03_Rock_07` | rock | 31.1, -2.0, 23.7 |
| `HG_Prop_W03_DeadTree_08` | dead tree | 6.1, 1.0, 24.2 |
| `HG_Prop_W03_LanternPost_03` | lantern post (blue-violet) | 54.0, -3.4, -28.5 |
| `HG_Prop_W03_Rock_10` | rock | -120.0, -2.4, -30.0 |
| `HG_Prop_W03_DeadTree_11` | dead tree | -139.8, -2.0, -84.5 |

The first five props on each map are inside the walk from the spawn to node 1, which is the stretch
the brief called empty. Every prop sits 0.12 studs into its floor and none floats.

## 4. The rules that were not changed

- **The town keeps its own day cycle.** No `Lighting` property was written on either map: not
  `ClockTime`, not `Brightness`, not `Ambient`, and no `Sky` or atmosphere was touched.
- **No cave darkness was added.** Nothing here darkens anything, by height or otherwise, so the
  "named cave area, player's own screen only" rule is untouched. The only new light comes from the
  six lantern posts' own `PointLight`s.
- **No place version was published.** No `save_place` call was made on either window.
- **`src` was not touched.** No file outside `captures/` was written.
- **Nothing already in either map was moved or deleted.** The new objects sit in three new folders
  per map, and the existing `HG_Mushroom_Ore`, `HG_OreNodes`, `HG_Geodes`, signs and lamps are as
  they were.

## 5. What this does not prove

- **The seam geometry is blocks, not BETA's meshes.** The hierarchy, part names and states are the
  same as `HG_Ore_Seam_01` in BETA, but the rock and crystal are parts here; the mesh ids were not
  carried across the two places. A node reads as a veined rock with a coloured crystal, not as the
  sculpted BETA seam.
- **The existing nodes on both maps still carry words.** W02's `HG_Mushroom_Ore` says Lumi, Nyx and
  Ashe, W03's `HG_Geodes` says Orin and Vesper, and four W02 nodes say Star. These six new nodes per
  map are graded by letter; the older ones were left alone, and that grade job is still open.
- **The creatures do not move.** They are anchored shells in the four BETA kinds; no walk, call or
  flee behaviour runs in these places because neither place runs the game code.
- **The stills needed a light.** W02 is near-black away from its lamps, as the brief says, so each
  still was shot with one temporary invisible `PointLight` beside the camera. All of them were
  deleted afterwards: `P139_` instances left in either place, 0.
- **W02's `+2` to `-108` walk is a spiral descent**, so the six nodes are stacked in depth rather
  than spread across the map's widest floor. That is where a player can walk today.

## Files

Eight stills in `captures/p139/w02-w03-dress/`: `w02-01-walk`, `w02-02-node1`, `w02-03-node3`,
`w02-04-node6`, `w03-01-walk`, `w03-02-node1`, `w03-03-node3`, `w03-04-node6`.

![W02: the walk from spawn, with the lantern post and the dead tree](w02-w03-dress/w02-01-walk.jpg)
![W03: node 1 on the rim, with one of the map's own lamp posts behind it](w02-w03-dress/w03-02-node1.jpg)
