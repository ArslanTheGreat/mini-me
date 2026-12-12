# The materials we use

Written 12 Dec 2026. One row per material family the game places. Nothing here is a plan: every
material and colour below is in the code or in the live place now.

**Where the numbers come from.** The BETA town place (`ad08a4a4-b86f-4ad8-9203-de108bdc0a36`) was
read in Play on 12 Dec 2026 at the server: **39,077 parts in `Workspace`, 12 materials**. The count in
the last column is that read. The two map places (W02 Hollow Lanterns `107283362385679`, W03 Lost
Meridian `86033568702773`) were not open, so their rows come from `plans/w02-w03-placement.md` and the
builders in `src/server/`, not from a live count. That is marked where it matters.

**Roughness.** Roblox does not give a part a roughness number. The material fixes the surface, so we
choose the material for how rough it looks and never paint roughness on. The game sets no
`SurfaceAppearance` roughness map anywhere; the uploaded pickaxes carry a colour map and a normal map
and no roughness map. If a surface needs a different roughness, change the material, not the part.

## The nine families

| family | Roblox material | colour range in use | roughness | where it is allowed | BETA parts |
| --- | --- | --- | --- | --- | ---: |
| **Stone** | `Slate` | `#1A2030` near-black to `#CEC6B0` pale sand | matte, no shine | floors, walls, rock, boulders, ore bodies, town walls and kerbs | 12,522 |
| **Stone, cast** | `Concrete` | `#3E4448` to `#EEEEE2` | matte, flat | paved ground, pads, wall patches, machine bases; never a rock or a wall face | 3,061 |
| **Ore face** | `Slate` body + `Neon` crystal | body `#1A2030` on W02, `#746450` on W03; crystal by grade: I `#A0AAB9`, II `#96C3E1`, III `#A0AFF0`, IV `#BE96EB`, V `#F5AF6E` | body matte, crystal glows | only `HG_Ore_*` nodes and the seam `Crystal` part; the crystal is the only neon on a node | 0 |
| **Timber** | `Wood` | `#443222` to `#786042`; posts `#4B3423`, dock deck `#664D35` | matte, grain | posts, branches, stumps, cabin frames, dock piles, tool handles | 1,247 |
| **Timber, sawn** | `WoodPlanks` | `#60442C` to `#E8DAB8` pale | matte, grain lines | decks, plank floors, crates, bridges, doors; never a whole rock or a wall | 8,133 |
| **Metal** | `Metal` | `#2C2E34` to `#52483D`, warm up to `#5C3426` | satin, slight shine | lantern frames, rails, machinery, pickaxe collars, door hinges | 94 |
| **Metal, rusted** | `CorrodedMetal` | `#787A7E` grey-brown | rough, patchy | BETA roofs, well housing, the cutting house, old machinery; never a new build | 1,307 |
| **Metal, tread** | `DiamondPlate` | `#3E4850` to `#E2E8F0` | glossy, raised tread | vehicle decks, tool grips, industrial floors; not in BETA yet | 0 |
| **Cloth** | `Fabric` | `#C4B28C` to `#F6EBCD`, sails to `#EEF6F6` | matte, soft | awnings, banners, sails, sacking, bedrolls, NPC cloth | 371 |
| **Glass** | `Glass` | `#2E3E4A` dark to `#96ECE8` pale aqua, tints to `#FF709C` | glossy, transparent | windows, panes, jars, display cases, cabin lights | 1,575 |
| **Water** | `Water` | `#3589A4` to `#5CBED6` | animated, reflective | lakes, sea, flooded bands, boat water; only in the map places | 0 |
| **Lantern glass** | `Neon` | W02 lamp `#26D6AA`, W03 lamp `#7C60EC`; town `#FFCD74` and `#F6CA6A` | emissive, no shading | the `Lamp` pane on a lantern post, lamp jars, seam crystals, eyes, rings | 668 |
| **Ground** | `LeafyGrass`, `Grass` | `#497E4D` to `#76C47E` | matte, tufted | the town floor and field ground cover | 9,300 |

The BETA column adds to **39,077**, which is every part in `Workspace`: no part in the town uses a
material that is missing from this table.

`Neon` is an accent material, not a body material. Any part bigger than a lantern pane that is neon is
a fault: it flattens the shape and it costs a light pass. The only large neon parts allowed are the ore
crystal, the arrival ring and the sighting beam.

## The ground set, by place

The town and the two maps do not use the same ground materials. This is the split today.

| place | ground material | note |
| --- | --- | --- |
| BETA town | `LeafyGrass` over `Concrete` paths, `Slate` kerbs | 9,300 grass parts, 3,061 cast parts |
| W02 Hollow Lanterns | `Slate` floor, `Slate` walls, `WoodPlanks` decking | from the builders and the placement file |
| W03 Lost Meridian | `Slate` floor in sand tones `#746450`, `Sandstone` bands | same source |
| Wilds, Archipelago, Crown Isle | `Grass`, `Sand` `#C4AA76`, `Sandstone` `#C4BCAA`, `Cobblestone` | main game, not BETA |
| Frost and lava bands | `Ice` `#9ADAE8` to `#BEF4FF`, `Basalt` `#26201E` to `#342E33`, `Snow` | main game, one band each |

## Everything else in use

Materials on parts that are not one of the nine families. They are allowed, but they have one job each.

| material | BETA parts | job | rule |
| --- | ---: | --- | --- |
| `SmoothPlastic` | 743 | skin, faces, hands, small fittings, UI props | skin and small parts only; never a floor, wall or rock |
| `Plastic` | 56 | legacy small parts | replace with `SmoothPlastic` on the next touch; no new part uses it |
| `Rock`, `Basalt`, `Granite`, `Limestone` | 0 | main-game rock in the volcano and cave bands | map places only, never the town |
| `Air` | 0 | an empty part material, and `Humanoid.FloorMaterial` when not grounded | not a look |

## The check: what is in the place but not in the table

Read live in BETA, 12 Dec 2026, `Workspace`, 39,077 parts:

- **Materials in use: 12.** `Concrete`, `CorrodedMetal`, `Fabric`, `Glass`, `LeafyGrass`, `Metal`,
  `Neon`, `Plastic`, `Slate`, `SmoothPlastic`, `Wood`, `WoodPlanks`. All but one are in the tables
  above.
- **Not in the table: `Plastic`, 56 parts.** It has no family. The table's rule is `SmoothPlastic` for
  those parts. Not fixed in this job.
- **In the table, zero parts in BETA:** `Rock`, `Basalt`, `Water`, `Sand`, `Sandstone`, `Ice`, `Snow`,
  `Cobblestone`, `DiamondPlate`. That is correct: they belong to the map places and the main game, not
  the town.
- **`Neon` on 668 parts** is the largest accent load. It is allowed, but a new neon body part would
  break the rule above.

## What this file does not prove

- No part's roughness, glow or transparency was photographed. The material names and colours are read
  from the place and the code; how they look under a lamp was not measured here.
- The two map places were not open, so their rows are the recorded placements, not a fresh count.
