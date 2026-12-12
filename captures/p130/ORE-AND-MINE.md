# p130 - Boofy's three claims, checked

Read-only. No edit, no save, no publish. Play in BETA `102583151469622` (mine) and in the two
worlds W02 `Hollow Lanterns` and W03 `Lost Meridian` (ore). 12 Dec 2026.

**Read this first:** the mine changed between two of my Play sessions. In the first session the
mouth walkway was at y 0.10 and covered by `Spur top`. In the later session the walkway planks were
at y 3.05 and `Spur top` had 105 open cells cut over the mouth. Boofy is saving while we measure, so
the mouth numbers below carry the session they came from.

## 1. The ore fix

Measured in Play in W02 and W03. The ore nodes are not in `HG_Ores` (that is the BETA copy). They
are `HG_Ore_Deep` in W02, `HG_Mushroom_Ore` in W02 and `HG_Geodes` in W03.

### W02 Hollow Lanterns - `HG_Ore_Deep`, ten nodes, not nine

| Node | Grade attribute | Mesh | Mesh visible | Trigger |
|------|-----------------|------|--------------|---------|
| HG_Ore_Deep_01 | **Outcrop** | SpecialMesh 101074141291433 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_02 | Star | SpecialMesh 118109224161727 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_03 | **Outcrop** | SpecialMesh 117080407710366 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_04 | Star | SpecialMesh 109539591462781 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_05 | **Outcrop** | SpecialMesh 101074141291433 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_06 | **Outcrop** | SpecialMesh 101074141291433 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_07 | Star | SpecialMesh 118109224161727 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_08 | **Outcrop** | SpecialMesh 101074141291433 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_09 | Star | SpecialMesh 118109224161727 | yes, transparency 0 | `Trigger` Part, invisible, no collide |
| HG_Ore_Deep_10 | **Outcrop** | SpecialMesh 117080407710366 | yes, transparency 0 | `Trigger` Part, invisible, no collide |

The trigger rename is real: every node carries a child Part named `Trigger`, size 4x4x4,
transparency 1.00, CanCollide false, and it holds the same `Grade` attribute as its node. There is
no `ProximityPrompt` on any of them.

### W02 Hollow Lanterns - `HG_Mushroom_Ore`, five nodes

`HG_Mushroom_01` Lumi, `_02` Nyx, `_03` Nyx, `_04` Ashe, `_05` Lumi. All five have a `Trigger` and a
visible MeshPart. These grades are colour names, not Star.

### W03 Lost Meridian - `HG_Geodes`, eight nodes

`HG_Geode_01` Orin, `_02` Orin, `_03` Orin, `_04` Vesper, `_05` Vesper, `_06` Orin, `_07` Vesper,
`_08` Orin. Every node has a `Trigger`. The ore is visible as regular parts (`BlackPool`,
transparency 0.12); there is no mesh part in this set. `HG_Geode_04` read as empty in Play because it
sits at z -1499, outside the streamed bubble - the client never receives its parts.

### Old ore sets and ServerStorage

`ServerStorage` is empty in both places as seen from Play. A Play client never receives
`ServerStorage` contents, so "the old ore sets moved to ServerStorage" cannot be checked from a
client at all. It needs a Studio Edit-mode look, which I did: both places also showed an empty
`ServerStorage` in Edit mode.

### One line

**The grade is wrong and the trigger is right.** Four of the ten W02 nodes are Star (02, 04, 07, 09)
and six are Outcrop; no W03 node is Star at all (five Orin, three Vesper). Every node I could see
has a `Trigger` part. Whether a script answers that trigger cannot be seen from a client.

## 2. The mine mouth after his fixes

| z | Floor (part) | Headroom | Overhead part | Rule |
|---|--------------|----------|---------------|------|
| 868 | **3.05** `Walkway plank` | **open** at x 4356 to 4364 | none | pass |
| 868 | 0.1 and 0.0 at x 4352 / 4368 | 5.7 / 5.8 | `Spur top` | fail (side strips) |
| 873 | 3.00 | **4.40** | `Chipped lintel` at 7.4 | **fail** |
| 879 | 3.00 | **open** | none | pass |
| 890 | 0.00 `HG_TownFloorPatch_South` | **5.80** | `Spur top` | **fail** |

- `Spur top` is at (4360, 7.0, 1030), size 92 x 2.4 x 328: it spans z 866 to 1194 at y 5.8 to 8.2.
  It **no longer covers the whole mouth**: 105 probe cells between z 860 and 888 are open. It still
  covers z 890 and further, and both side strips at x 4352 and x 4368.
- Walkway planks are at **y 3.05** (four planks, 10 x 0.2 x 2.7, at z 860, 863, 866, 869). In the
  earlier session they were at y 0.10. The landing/floor patch reads 0.00 at z 884 to 890.
- Sill at (4352, 4.90, 873), 0.9 of headroom above it.

### The two entry flights

| Flight | Parts | Rise | Run | Rule |
|--------|-------|------|-----|------|
| Entry stair | 22 x `Step` 12 x 1.8 x 2.6, z 882 to 924, y 0.93 down to -23.47 | **1.16** | **2.00** | pass (under 2) |
| Seam flight by the timber floor | `Seam step 1..3` 4 x 0.3 x 5 + `Seam landing` 9 x 0.4 x 9 at (4345..4356, -33, 908.9) | **0.90** | **3.50** | pass (under 2) |

Against the rule: no riser is over 2 (1.16 and 0.90), but overhead still fails at z 873 (4.40) and
z 890 (5.80). The mouth is half open: the centre of the walkway is open to the sky at z 868 and 879,
and closed again at z 873 by the lintel and from z 884 by the floor patch and `Spur top`.

## 3. What is still floating

Probe: every BasePart in the mine box (x 4250 to 5100, z 820 to 1660, y -130 to 40, ore excluded),
with nine points on the bottom face cast 6 studs down. A part with no hit within 1.5 studs under any
of the nine points is floating. Then a 200-stud ray finds how far the nearest part below really is.

**Count: 2,184 of 3,910 parts float (56%).** 1,843 of those also touch nothing within 1.6 studs on
any side.

| Family | Floating parts |
|--------|----------------|
| `HG_HoleGrid` (12 x 1 x 12 `Tier floor` / `Timber floor` tiles) | 647 |
| `HG_DeepTrail` (posts, planks, supports) | 383 |
| `Tree` (leaf and canopy parts) | 312 |
| `HG_RusticShapes` (ivy strips and ends) | 192 |
| `CavernShaft` | 71 |
| `Scaffold` | 52 |
| `Tier_vault` | 48 |
| `HG_RusticFinish` | 43 |
| `Tier_timber` | 42 |
| `Town wall ivy` | 35 |

### Worst five

All five have **nothing** within 200 studs directly below them.

| # | Part | Coordinates | Parent |
|---|------|-------------|--------|
| 1 | `Tier floor` | 4380.0, -68.7, 1060.0 | HG_HoleGrid |
| 2 | `Ivy strip` | 4497.2, 32.3, 1022.8 | HG_RusticShapes |
| 3 | `Timber floor` | 4384.0, -30.5, 908.0 | HG_HoleGrid |
| 4 | `Tier floor` | 4384.0, -68.7, 1028.0 | HG_HoleGrid |
| 5 | `Tier floor` | 4396.0, -68.7, 1044.0 | HG_HoleGrid |

### His own list

| Item | Still there? | Floating? | Worst coordinate |
|------|--------------|-----------|------------------|
| Lanterns at x 4343.6 and x 4376.4, y -95.4, z 1110 to 1170 | yes | **yes, 17 `Lantern` parts** | 4343.6, -95.4, 1158.0, drop 22.0 to the vault floor |
| `Fill` | yes | **yes, 1** | 4360.0, -94.2, 1140.0, drop 23.0. The earlier session also found one at 4360.0, -20.2, 930.0 |
| Eight trail parts | yes | **yes, 383 trail parts float** | `HG_DeepTrail_Support` 4415.4, 16.6, 1029.3 |

So none of his list is fixed. The lantern cage is supported; the lantern itself inside it is not.

### What this count cannot say

- Streaming is on. A part outside the bubble reads as "nothing under it", which inflates the count.
- Leaves, ivy and small decoration count under this rule. They look like floating to a ray and are
  not necessarily a fault.
- The 1.5-stud rule is strict: a part that bridges between two walls has nothing under it and counts.

## The still

`mouth-01.jpg` - the mouth from above the rock rim, looking down the walkway between the gate posts,
with the bank behind. The rock lip in the foreground is the `Spur top` edge. Taken in Play, HUD off.

## Files

- `captures/p130/ORE-AND-MINE.md` (this file)
- `captures/p130/mouth-01.jpg`
