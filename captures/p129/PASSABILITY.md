# p129 - passability of the whole mine

Probe grid, read-only, in **Play** on BETA `102583151469622`, 12 Dec 2026, player `Mundane_Lion`.
One column every **4 studs** along each route. Nothing edited, nothing saved.

The rule: a riser under **2 studs** needs no jump; nothing overhead under **7.3 studs** blocks a
jump (jump rise 7.31, body 5 studs).

At each column I recorded:

1. **Headroom**: a ray up from the floor to the first part above it.
2. **Riser ahead**: the floor 3 studs ahead in the walking direction, minus this floor.
3. **Floor continuity**: a floor within 1.5 studs of the current floor, 3 studs ahead.

Kinds: **lid** = headroom under 5 (the body does not fit), **low ceiling** = 5 to 7.3 (the body
fits, a jump does not), **tall riser** = riser over 2, **gap** = no floor 3 studs ahead.

## The table, worst first

| # | Route | Point (x, y, z) | Headroom | Riser ahead | Kind | What is overhead / ahead |
|---|-------|-----------------|----------|-------------|------|--------------------------|
| 1 | vault pocket | 4333, -118, 1128 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 2 | vault pocket | 4333, -118, 1132 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 3 | vault pocket | 4333, -118, 1136 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 4 | vault pocket | 4333, -118, 1140 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 5 | vault pocket | 4333, -118, 1144 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 6 | vault pocket | 4333, -118, 1148 | **1.0** | 0.0 | **lid** | `Pack wall` at -117 |
| 7 | vault pocket | 4333, -118, 1152 | **1.0** | -99 | **lid** | `Pack wall`; no floor ahead |
| 8 | vault tier | 4360, -118, 1178 | **4.0** | -99 | **lid** | `End wall`; the route ends |
| 9 | mouth walkway | 4360, 0.2, 866 | **5.6** | 0.0 | **low ceiling** | `Spur top` at 5.8 |
| 10 | mouth walkway | 4360, 0.2, 870 | **5.6** | 0.5 | **low ceiling** | `Spur top` at 5.8 |
| 11 | street to mouth | 4360, 0.2, 868 | **5.6** | -0.1 | **low ceiling** | `Spur top` at 5.8 |
| 12 | entry stair 1 | 4360, 0.1, 881 | **5.7** | -0.1 | **low ceiling** | stair roof |
| 13 | entry stair 1 | 4360, 0.0, 885 | **5.8** | 0.0 | **low ceiling** | stair roof |
| 14 | entry stair 1 | 4360, 0.0, 889 | **5.8** | 0.0 | **low ceiling** | stair roof |
| 15 | entry stair 1 | 4360, 0.0, 893 | **5.8** | 0.4 | **low ceiling** | stair roof |
| 16 | entry stair 2 | 4360, -17.9, 896 | **6.0** | -0.1 | **low ceiling** | stair roof |
| 17 | entry stair 2 | 4360, -18.0, 900 | **6.1** | 0.0 | **low ceiling** | stair roof |
| 18 | dark tier | 4360, -76, 1002 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 19 | dark tier | 4360, -76, 1010 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 20 | dark tier | 4360, -76, 1018 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 21 | dark tier | 4360, -76, 1026 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 22 | dark tier | 4360, -76, 1030 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 23 | dark tier | 4360, -76, 1034 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 24 | dark tier | 4360, -76, 1038 | **6.5** | 0.0 | **low ceiling** | the timber tier floor at -69.5 |
| 25 | entry stair 2 to timber | 4360, -18, 900 | 6.1 | **-16.0** | **gap** | the landing ends; the timber floor is 16 studs down at z 908 |
| 26 | deep trail | 4387.6, 9.0, 1040.1 | open | -6.0 | **gap** | a missing deck piece |
| 27 | deep trail | 4571.3, 15.0, 802.1 | open | -5.0 | **gap** | a missing deck piece |
| 28 | deep trail | 4552.1, 15.0, 828.3 | open | -5.0 | **gap** | a missing deck piece |
| 29 | deep trail | 4557.3, 15.0, 812.6 | open | -5.0 | **gap** | a missing deck piece |
| 30 | deep cavern | - | - | - | **gap** | `HG_DeepCavern` has 0 parts: no route exists |

**30 rows.** The deep trail has no lid: it is outdoors, headroom is open, and its only faults are the
four missing deck pieces (36 grid cells in p126). The deep cavern has no geometry at all.

## The three worst

1. **Vault pocket, 4333, -118, 1128 to 1152 - headroom 1.0 studs.** A `Pack wall` sits 1 stud above
   the pocket floor for the whole 24-stud room. The body is 5 studs: a player cannot stand there.
2. **Vault tier end, 4360, -118, 1178 - headroom 4.0 studs.** The `End wall` is 4 studs above the
   arena floor at the far end, and the floor stops there.
3. **Mouth walkway, 4360, 0.2, 866 and 870 - headroom 5.6 studs.** `Spur top` sits 5.6 studs above
   the walkway that leads to the mouth. The body fits with 0.6 studs to spare and a jump is
   impossible. The street at z 868 has the same lid.

## Is any route completely passable today?

**No.** Route by route, measured samples that break the rule:

| Route | Bad samples / samples | Verdict |
|-------|----------------------|---------|
| street to mouth | 1 / 6 | clear until z 866, then the Spur top lid at z 868 |
| mouth walkway | 2 / 4 | low ceiling 5.6 over the whole walkway |
| entry stair 1 | 4 / 4 | low ceiling 5.7 to 5.8 |
| entry stair 2 | 2 / 2 | low ceiling 6.0 to 6.1, then a 16-stud gap to the timber floor |
| timber tier | 1 / 15 | the route end only: 13.3 headroom, no risers. **Clear inside.** |
| timber pocket | 4 / 7 | these are shard tops above the floor, not a lid: the room has 12.0 headroom |
| dark tier | 11 / 15 | low ceiling 6.5 for the whole room |
| dark pocket | 1 / 7 | the route end only |
| vault tier | 1 / 20 | the end wall only. **Clear inside.** |
| vault pocket | 7 / 7 | lid 1.0 for the whole room |
| deep trail | 4 gaps | no lid; four missing deck pieces |
| deep cavern | - | no geometry |

The timber tier and the vault tier floors read clear, but no route from the street to them passes:
the mouth walkway (5.6), both entry stair flights (5.7 to 6.1) and the dark tier (6.5) all block a
jump, and the stair landing drops 16 studs to the timber floor.

## The still

`passability-01.jpg` - the mouth from the rim above it: the character on the Spur top edge, the
timber portal and the bank behind, and the walkway under the rock lip in the foreground. The
character cannot step down onto the walkway; the lip is the 5.6-stud lid that shows as row 9 to 11
of the table. Third person, HUD off, taken in Play.

The vault pocket (row 1 to 7, headroom 1.0) is a sealed room behind `Pack wall`; it cannot be
photographed from outside, so the still is of the mouth, the third worst point.

## What this could not do

- The deep trail was probed along a straight line first; that line leaves the deck, so I kept the
  p126 gap coordinates (measured on the deck) instead of the straight-line numbers.
- The 4-stud grid can step over a single missing plank. The trail gaps come from p126's 3.5-stud
  grid, which found 36 cells in 4 clusters.
- The timber pocket rows are shard tops, not a ceiling: the up-ray hit a loose shard 1 to 3 studs
  above the floor. The room's real headroom is 12.0.
