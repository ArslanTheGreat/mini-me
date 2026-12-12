# p131 - floating parts, four classes

Read-only in Play. No edit, no save, no publish. 12 Dec 2026.
Mine and town: BETA `102583151469622`. Worlds: W02 `Hollow Lanterns`, W03 `Lost Meridian`.

## The probe, tightened

Same under-support rule as p130: nine points on the bottom face of every BasePart, cast 6 studs
down; a part with no hit within 1.5 studs under any of the nine points floats.

Two fixes since p130, and they are why the counts fell a lot:

1. A part whose base point sits **inside another part** is now counted as supported. p130 called
   every tile embedded in a rock a floating part. Decoration went from 542 to 114 this way.
2. `drop` is the distance to the nearest part below, cast 200 studs, from the base point. "none"
   means nothing at all within 200 studs.

4,000 parts, 9 rays each, plus a containment test per part. One part per row, no models.

## Counts, four classes, three places

| Place | Parts | Structure | Fixture | Decoration | Unknown |
|-------|-------|-----------|---------|------------|---------|
| **Mine** (x 4250-5100, z 820-1660) | 3,926 | **596** of 963 | 64 of 314 | 114 of 775 | 585 of 1,874 |
| **Town** (x 3800-4250, z 640-960) | 7,947 | **507** of 765 | 104 of 362 | 135 of 1,760 | 660 of 5,060 |
| **W02 Hollow Lanterns** | 1,623 | **244** of 266 | 19 of 113 | 0 of 0 | 665 of 1,244 |
| **W03 Lost Meridian** | 1,739 | **102** of 160 | 54 of 156 | 2 of 2 | 660 of 1,421 |

W02 is the worst place by share: 244 of its 266 structure parts float - 92%. The mine is 62%,
the town 66%, W03 64%.

## The mine, structure only, full list

479 of the 596 are `HG_HoleGrid` tiles (12 x 1 x 12, named `Tier floor` / `Timber floor`) in four
plates. They are listed here as four rows, then the other 117 follow one by one.

| # | Part | Coordinates | Support below | Same-level neighbour | Parent | Size |
|---|------|-------------|---------------|----------------------|--------|------|
| G1 | Tier floor x 180 | y -18.5, z 828-884 | none in 200 | 4.00 (next tile) | HG_HoleGrid | 12x1x12 |
| G2 | Tier floor x 93 | y -30.5, z 884-968 | none in 200 | 4.00 | HG_HoleGrid | 12x1x12 |
| G3 | Tier floor x 88 | y -62.5, z 968-1024 | none in 200 | 4.00 | HG_HoleGrid | 12x1x12 |
| G4 | Tier floor x 118 | y -113.5, z 1088-1152 | none in 200 | 4.00 | HG_HoleGrid | 12x1x12 |
| 1 | HG_TownFloorPatch_East | 4492.5, -1.0, 840.0 | none in 200 | 44.15 (Ivy end) | Workspace | 105x2x130 |
| 2 | HG_TownFloorPatch_Seam | 4422.0, -1.0, 850.0 | none in 200 | 17.86 (Ivy end) | Workspace | 46x2x44 |
| 3 | Floor | 4360.0, -35.0, 930.0 | none in 200 | none (99) | Tier_timber | 30x2x60 |
| 4 | Wall | 4376.2, -26.0, 930.0 | none in 200 | 0.15 (Post) | Tier_timber | 2x16x60 |
| 5 | Floor | 4333.0, -35.0, 930.0 | none in 200 | 9.00 (Step) | Pocket_timber | 24x2x24 |
| 6 | WallBanner | 4568.5, 28.0, 984.7 | none in 200 | 34.44 (Ivy) | HG_Town_G9_Props | 1x16x7 |
| 7 | Wall moss | 4567.2, 36.8, 985.2 | none in 200 | 44.30 (Canopy light) | HG_Verdant_Pass | 2x2x2 |
| 8 | Wall moss | 4567.0, 33.7, 985.3 | none in 200 | 44.11 (Canopy mid) | HG_Verdant_Pass | 2x2x2 |
| 9 | Floor | 4360.0, -77.0, 1030.0 | none in 200 | 27.00 (Spur wall) | Tier_dark | 30x2x60 |
| 10 | Wall | 4376.2, -67.0, 1030.0 | none in 200 | 0.15 (Post) | Tier_dark | 2x18x60 |
| 11 | Floor | 4333.0, -77.0, 1030.0 | none in 200 | 3.00 (Spur wall) | Pocket_dark | 24x2x24 |
| 12 | HG_DeepTrail_Deck | 4430.5, 35.6, 1049.8 | none in 200 | 1.30 (Deck) | HG_DeepTrail | 8x1x8 |
| 13 | Floor | 4360.0, -119.0, 1140.0 | none in 200 | none (99) | Tier_vault | 36x2x80 |
| 14 | Floor | 4330.0, -119.0, 1140.0 | none in 200 | 5.75 (Arena rim) | Pocket_vault | 24x2x24 |
| 15 | Wall | 4379.2, -105.0, 1140.0 | none in 200 | 0.15 (Post) | Tier_vault | 2x26x80 |
| 16 | HG_DeepTrail_Deck | 4764.1, 8.4, 1314.1 | none in 200 | 4.50 (Deck) | HG_DeepTrail | 8x1x8 |
| 17 | HG_DeepTrail_Deck | 4769.7, 8.9, 1319.7 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 18 | HG_DeepTrail_Deck | 4775.3, 8.7, 1325.3 | none in 200 | 4.50 (Deck) | HG_DeepTrail | 8x1x8 |
| 19 | HG_DeepTrail_Deck | 4781.0, 8.5, 1331.0 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 20 | HG_DeepTrail_Deck | 4786.6, 8.2, 1336.6 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 21 | HG_DeepTrail_Deck | 4792.2, 8.0, 1342.2 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 22 | HG_DeepTrail_Deck | 4797.8, 7.8, 1347.8 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 23 | HG_DeepTrail_Deck | 4803.5, 7.6, 1353.5 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 24 | HG_DeepTrail_Deck | 4809.1, 7.3, 1359.1 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 25 | HG_DeepTrail_Deck | 4814.7, 7.1, 1364.7 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 26 | HG_DeepTrail_Deck | 4820.4, 6.9, 1370.4 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 27 | HG_DeepTrail_Deck | 4826.0, 6.7, 1376.0 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 28 | HG_DeepTrail_Deck | 4831.6, 6.4, 1381.6 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 29 | HG_DeepTrail_Deck | 4837.3, 6.2, 1387.3 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 30 | HG_DeepTrail_Deck | 4842.9, 6.0, 1392.9 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 31 | HG_DeepTrail_Deck | 4848.5, 5.7, 1398.5 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 32 | HG_DeepTrail_Deck | 4854.1, 5.5, 1404.1 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 33 | HG_DeepTrail_Deck | 4859.8, 5.3, 1409.8 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 34 | HG_DeepTrail_Deck | 4865.4, 5.1, 1415.4 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 35 | HG_DeepTrail_Deck | 4871.0, 4.9, 1421.0 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 36 | HG_DeepTrail_Deck | 4876.7, 4.6, 1426.7 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 37 | HG_DeepTrail_Deck | 4882.3, 4.4, 1432.3 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 38 | HG_DeepTrail_Deck | 4887.9, 4.2, 1437.9 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 39 | HG_DeepTrail_Deck | 4893.5, 4.0, 1443.5 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |
| 40 | HG_DeepTrail_Deck | 4899.2, 3.8, 1449.2 | none in 200 | 4.53 (Deck) | HG_DeepTrail | 8x1x8 |

Rows 16 to 40 are one chain: 25 deck tiles running from (4764, 1314) to (4899, 1449), falling from
y 8.4 to 3.8, each about 8x1x8, with 4.5 studs of air between tiles and nothing under them.

## The worst five

Ranked by what the player can fall through and how much of the route it covers. Distance to support
is the same for all of them: nothing within 200 studs.

| # | Part | Coordinates | Support below | Size |
|---|------|-------------|---------------|------|
| 1 | HG_DeepTrail_Deck chain, 25 tiles | 4764.1, 8.4, 1314.1 to 4899.2, 3.8, 1449.2 | none in 200 | 8x1x8 each |
| 2 | HG_HoleGrid plate, 180 tiles | y -18.5, z 828 to 884 | none in 200 | 12x1x12 each |
| 3 | HG_TownFloorPatch_East | 4492.5, -1.0, 840.0 | none in 200 | 105x2x130 |
| 4 | HG_TownFloorPatch_Seam | 4422.0, -1.0, 850.0 | none in 200 | 46x2x44 |
| 5 | Tier timber floor | 4360.0, -35.0, 930.0 | none in 200 | 30x2x60 |

## What the player sees at the worst ten

| # | Part | What you see standing on it | Class |
|---|------|-----------------------------|-------|
| 1 | HG_DeepTrail_Deck chain | A line of loose 8x8 planks over the canyon, each 4.5 studs from the next; the gap is wider than the body, so you fall through between planks. Nothing under the planks. | **hole** |
| 2 | HG_HoleGrid, y -18.5 (180 tiles) | A floor made of 12x12 tiles with 4-stud gaps between them, dark under it. Every gap takes a player. | **hole** |
| 3 | HG_TownFloorPatch_East | A 105x130 plate at y -1 under the town ground: it covers a hole in the town floor, and under the plate there is nothing for 200 studs. | **hole** |
| 4 | HG_TownFloorPatch_Seam | The same, 46x44, on the seam side of the town. | **hole** |
| 5 | Tier_timber Floor | The tier floor itself, 30x60. Under it: nothing. It reads as a slab over the drop to the dark tier, with no rock or column touching it. | **free slab** |
| 6 | Tier_vault Floor | The same at the vault, 36x80, the lowest floor in the mine. | **free slab** |
| 7 | Pocket_timber Floor | A 24x24 pocket floor whose nearest same-level part is a step 9 studs away: you see a strip of open air between the pocket and the tier. | **free slab** |
| 8 | Tier_dark Floor | The dark tier floor, 30x60, 27 studs from the spur wall: the plate does not reach the wall you stand beside. | **free slab** |
| 9 | Tier_timber Wall | A wall panel 0.15 studs from its post: a hairline gap the whole height, so the panel was never joined to the post. | **unjoined** |
| 10 | Tier_vault Wall | The same, 2x26x80 against its post, 0.15 studs off. | **unjoined** |

### The hole that matters most

**Row 2, the `HG_HoleGrid` plate at y -18.5.** It is the entry tier floor: 180 tiles, the first
floor a player walks after the entry stair, with 4-stud gaps between tiles and nothing under them.
Row 1, the trail deck, is worse per metre but it sits far out on the deep trail; row 2 is on the
only way into the mine, and 4 studs is twice the player's width.

## What this still cannot say

- Streaming is on in all four places: a part outside the load bubble reads as unsupported. W02 and
  W03 were measured around their spawn, so their far corners are undercounted.
- Terrain counts as support (a ray hits it), so parts on the ground are clear.
- A part welded to another part's side, with nothing under it, still counts. That is why the tier
  walls show up: they are joined to nothing at 0.15 studs, which is a real gap but not a fall.
- "drop = none" is the honest measurement, but a plate 200 studs over nothing and a plate 3 studs
  over nothing both read "none". Height above the void needs a second probe.
