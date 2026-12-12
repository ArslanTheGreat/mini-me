# p128 - are the seams stable, and is the 4.1-stud step real?

Read-only in **Play** on BETA `102583151469622`, 12 Dec 2026, through the hub bridge, player
`Mundane_Lion`. No part edited, nothing saved, nothing published.

## 1. Seam counts, four fresh Plays

Each run: Play stopped, Play started, 34 s wait, then the count.

| Run | Nodes with `SeamTier` | Where they live | Parts named `Seam*` | `SeamCount` attr | `BETA_Nodes` children | Tier seam parts (timber / dark / vault) |
|-----|----------------------|-----------------|---------------------|------------------|-----------------------|------------------------------------------|
| 1 | **52** | `BETA_Nodes` (52 Models) | 8 (`HG_AreaLight` 1, `HG_SeamFloor` 7) | 52 | 64 | 0 / 0 / 0 |
| 2 | **52** | `BETA_Nodes` (52 Models) | 8 | 52 | 64 | 0 / 0 / 0 |
| 3 | **52** | `BETA_Nodes` (52 Models) | 8 | 52 | 64 | 0 / 0 / 0 |
| 4 (after a reload) | **52** | `BETA_Nodes` (52 Models) | 8 | 52 | 64 | 0 / 0 / 0 |

**The seams are stable: 52 in every run.** The count does not change.

**Correction to p127.** p127 said the three tiers have no seams. That was my measurement error: I
counted parts inside the tier models. The seams are built into the tier models and then **moved to
`workspace.BETA_Nodes`** (`VillageCavern.luau`: `local nodes = workspace:FindFirstChild("BETA_Nodes")`
… `seamModel.Parent = nodes`). So the tier models hold no seam parts, and the seams are siblings of
the tiers, not children. The 52 are: 8 timber + 5 timber pocket + 10 dark + 6 dark pocket + 12 vault
+ 8 vault pocket + 3 surface outcrops.

What the tiers hold instead: walls, floors, ceilings, lanterns, lantern cages, posts, rails,
sleepers, shaft rails, shaft posts, cross beams, door jambs, door heads, a mine cart, a pocket room,
and the vault arena (arena floor, rim, inset, buttresses, braziers). Part counts: timber 80, dark
41, vault 72.

## 2. The step and the jump

Jump numbers, measured on a flat spot: **JumpPower 50, standing jump rise 6.93 studs** (second run
7.31). The body is 5 studs tall, so a jump needs 5 studs of clear space above the head.

| Stuck point | Foot y | Headroom | Best step up | Where the step is | Jump at walk 18 | Jump at sprint 26 |
|-------------|--------|----------|--------------|-------------------|-----------------|-------------------|
| 4313.4, 7.9, 929.3 | 5.10 | **3.90** | **6.93** | 4319.4, 12.0, 929.3 (east) | rise **0.04** | rise **0.06** |
| 4354.2, 2.9, 870.2 | 0.10 | 5.70 | 12.20 | 4352.8, 12.3, 871.6 | not tested | not tested |
| 4367.5, 15.3, 950.5 | 12.50 | 12.50 | 13.50 | 4365.5, 26.0, 950.5 | not tested | not tested |

**The 4.1-stud step is not the block.** The step ahead is 6.93 studs, and the jump rise is 6.93 to
7.31, so the step is at the edge of a jump. The real block is the **3.90-stud headroom**: the
character is wedged under a rock lip, so it cannot leave the ground at all. At walk 18 it rose
0.04 studs, at sprint 26 it rose 0.06 studs. Walk speed makes no difference: the ceiling stops the
jump before it starts.

The other two points are blocked by height alone: 12.20 and 13.50 studs are both above the 7.31-stud
jump.

## 3. The four numbers that decide whether a player can get in and out

1. **Street at the mouth: y 3.0. Mouth landing and walkway: y 0.1.** The entrance is **2.9 studs
   below** the surface the player walks on.
2. **`Spur top` slab: y 5.8 to 8.2**, over the whole mine footprint (x 4316..4404, z 866..1611). It
   is a solid lid over the mouth.
3. **Entry stair: top y 0.1 at z 881, bottom y -18 at z 896.** 13 steps, 1.5 rise, 1.25 run (54°).
   The second flight, (4360, -18, 896) to the timber floor -34 at z 900, is **11 steps of 1.45 rise
   and 0.36 run**: a ladder, not a stair.
4. **Jump rise 7.31 studs, body 5 studs.** Any step above 2 studs needs a jump, and any ceiling
   under 7.3 studs above the foot blocks the jump.

## 4. The two fixes, ranked

### Fix 1 (do this first): a walkable way in

Nothing else matters until a player can reach the mouth. Three numbers change:

- **Raise the mouth landing and the walkway from y 0.1 to y 3.0** (+2.9), so they meet the street.
- **Cut an opening in `Spur top`**: x 4354..4366 (12 wide), z 866..881 (15 long), from y 5.8 to 8.2.
- **Rebuild the entry stair at 1.2 rise / 2.0 run**: from (4360, 3.0, 881) down to (4360, -18, 917).
  That is 21 studs of drop, 18 steps, 36 studs of run. The current 1.5 / 1.25 stair is 54° and too
  steep to walk.
- **Rebuild the second flight**: from (4360, -18, 917) to the timber floor -34 at (4360, -34, 945).
  That is 16 studs of drop, 14 steps of 1.2 rise and 2.0 run, 28 studs of run.

### Fix 2 (after Fix 1): a walkable way out

The same stair, walked up. The tier stairs already work and need no change: timber -34 to dark -76
and dark -76 to vault -118 are 42 studs each, 28 steps of 1.5 rise and 1.5 run (45°), which a player
can climb. Once the entry stair is walkable, the way out is the way in.

### The numbers for Boofy, one line each

- Mouth landing: y 0.1 → **3.0**.
- Walkway: y 0.1 → **3.0**.
- `Spur top` opening: **x 4354..4366, z 866..881, y 5.8..8.2**.
- Entry stair flight 1: **18 steps, rise 1.2, run 2.0**, (4360, 3.0, 881) → (4360, -18, 917).
- Entry stair flight 2: **14 steps, rise 1.2, run 2.0**, (4360, -18, 917) → (4360, -34, 945).
- Tier stairs: keep **1.5 rise / 1.5 run** (42 studs drop, 28 steps).
- Jump budget: **7.31 studs** rise, **5 studs** body, so keep every riser at or under 2 studs and
  every ceiling at least 7.3 studs above the tread.

## The still

`step-01.jpg` - the character at 4313.4, 7.9, 929.3, wedged in the gap under the rock lip: only the
legs show, the rock face is in front and the town is above. This is the point where the jump test
gave a 0.04-stud rise. Third person, HUD off, taken in Play.

## What this could not do

- The jump tests at the mouth pocket and the bank terrace were measured with rays, not with a
  character jump: the walker could not reach those two points in this session. Their steps (12.20
  and 13.50 studs) are above the measured 7.31-stud jump, so the result does not depend on the test.
- The four seam counts are four separate Plays in one Studio session, not four separate Studio
  launches.
