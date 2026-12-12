# p132 - fall test on the entry floor

Read-only in Play, BETA `102583151469622`, 12 Dec 2026. No edit, no save, no publish. Play is off.

## The headline, and a correction to p131

**There is no hole in the `HG_HoleGrid` plate.** The p131 "4-stud gaps" were my mistake. In that
probe I ignored neighbours that touch (`gp > 0.05`), so the "nearest neighbour" it reported was the
nearest *non-touching* part, 4 studs away. The tiles are 12 x 1 x 12 at an 8-stud pitch, so they
overlap each other by 4 studs. The plate is solid.

Measured now, straight down the walk line and over the whole plate:

| Test | Result |
|------|--------|
| Grid over the plate, x 4258-4402, z 820-890, step 2 | 2,628 cells, **0 missing** |
| Line x 4352, z 822-888, step 0.5 | 0 missing of 133 |
| Line x 4360 | 0 missing of 133 |
| Line x 4368 | 0 missing of 133 |
| Line x 4376 | 0 missing of 133 |

The same rule applies to the deep trail deck (item 4).

## 1. The walk

Route: village spawn to the mouth, then south to the timber floor. Twice: WalkSpeed 18 and 26.
At every 0.1 s sample I cast 6 studs down from the foot; a foot with more than 3 studs of air under
it counts as over a gap. A fall is a Freefall state that ends more than 3 studs lower.

| Run | Speed | Samples | Samples over a gap | Gap crossings | Falls | Route reached |
|-----|-------|---------|--------------------|---------------|-------|---------------|
| 1 | 18 | 409 | **0** | **0** | **0** | 1 of 5 waypoints |
| 2 | 26 | 409 | **0** | **0** | **0** | 1 of 5 waypoints |

**Falls: no. Count: 0.** But this is not a clean pass of the plate, because the character never
reached it. In both runs it stopped at **(4360.3, -2.0, 893.8)** and **(4360.7, -2.1, 894.0)**: the
bottom of the entry stair, above the entry tier. It did not fall; it was blocked.

What that means: on the only route in, the player cannot get from the stair onto the entry tier.
That is a bigger finding than the plate, and I did not expect it.

## 2. What is under the plate

There are no gaps to probe, so these five rays go down from just under the plate (y -19.5) at the
same z values that were asked for.

| z | Under the plate | Drop |
|---|-----------------|------|
| 830 | **nothing** down to y -419 | 400+ |
| 845 | **nothing** down to y -419 | 400+ |
| 860 | **nothing** down to y -419 | 400+ |
| 875 | **nothing** down to y -419 | 400+ |
| 884 | `Timber floor` at y -30.0 | **11.0** |

So the plate is not a hole and not a lid. It is a solid slab with nothing under four of its five
sample columns: a **free slab** over the void, exactly as the class table said, with the timber
floor only at its far edge.

## 3. The town patches

Profile across the seam at z 850, from x 4394 to x 4448, every 2 studs:

- the top surface reads **0.00** for the whole span, with no step and no missing sample,
- then at x 4450 the surface jumps to **11.90**, which is a wall or building, not a floor.

Profile across the east patch at z 840, x 4434 to x 4560: surface 0.00 from x 4434 to x 4500, wall
at 11.90 at x 4450, then 0.00 again to x 4502, then **no floor** from x 4546 out to x 4560 (that is
past the patch edge, over the hillside, not a hole in the town).

**In one line: the join is flush.** The patch top and the town floor both sit at y 0.00, with no
step and no gap at the seam. What a player sees at the join is a flat surface, not an edge.

## 4. The deep trail deck

28 `HG_DeepTrail_Deck` tiles between (4740, 1290) and (4920, 1470), sorted along the run.

- **Continuous: yes.** Every tile touches the next one: gap 0.00 on all 27 joins.
- **Biggest gap: 0.00 studs.**
- The tiles step gently: the height changes by +0.46, then -0.21, -0.22, -0.23 ... about 0.22 per
  tile, so the run is a shallow ramp, not a jump line.

The deck is a solid walkway along its own line. The 4.5-stud "gaps" in p131 were the same metric
error as the plate.

## What is still open

- The character never stood on the entry plate, so the walk does not prove the plate is walkable.
  What is proven is that it is continuous (0 missing cells of 2,628) and that it has nothing under
  most of it.
- The block at (4360, -2, 894) is new and unexplained. The walker stops there at both speeds, on
  the entry stair, before the tier. That needs its own look.
- The still is the entry stair from above, looking down to the mouth, with the character's portrait
  in frame. There is no gap at the entry floor to photograph.

## Files

- `captures/p132/FALL-TEST.md` (this file)
- `captures/p132/entry-floor.jpg`
