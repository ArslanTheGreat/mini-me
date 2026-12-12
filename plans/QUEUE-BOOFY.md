# QUEUE-BOOFY - Boofy's half

Boofy owns the map parts, spawns, floors, ore nodes, pads, names, signage and every Play test.
This chat owns the code in `BetaServer`, `Shared` and `BetaClient`. One writer per file.

The owner's rule, 12 Dec 2026: **never stop.** Start the first NEXT job the moment NOW finishes.
The rules live in `docs/STANDING-RULES.md` as one row each: never-stop, never-idle, two-clocks,
read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read them there;
this file does not copy them. Never publish a place version. A save needs the lock in
`SAVE-LOCK.md` and a before-and-after part snapshot that passes `scripts/save_gate.py`.

## DONE

| date | job |
|---|---|
| 2026-12-12 | The four small map fixes: both dead warp plates point at Wellmouth, the Lost `ReturnPad` prompt is off, 128 loose parts in `ServerStorage.HG_OreNodes` are anchored, the floating cap is down at y 88.31 with a 0.00 gap. Hollow Lanterns saved 27, Lost Meridian 28 |
| 2026-12-12 | The bench across the west warp plate moved whole to (4010, 2.15, 776): spawn to plate 81.0 studs and back 81.5, 0 stalls |
| 2026-12-12 | Town route walks at walk speed 16, with a real character: east gate 684.8 studs and 11.6 clear, market stair 985.7 studs, both warp plates clear. The travel doors failed at 2.9 clear, which is now fixed in code at 8.00 |
| 2026-12-12 | Ore fixed in both new maps: nine nodes carry their own grade word, the child part is named `Trigger`, the old ore sets are parked in `ServerStorage`, not deleted |
| 2026-12-12 | Arrival spots and floor heights measured for both new maps, and six of the seven place-only debts paid |
| 2026-12-12 | Shadow trim planned on the 96.06 MB shadowmap: `CastShadow` off small parts in `HG_Town_G0`, with the before and after render memory to be posted |

**Held by PARTNER while your board is quiet:** the promenade riser at x 4360, z 894.9, the
floating parts and the rock skirt under the mine entry plate. They are written in
`plans/BOOFY-CLAIM.md` with what not to touch and when they come back. Do not edit those three
while the claim holds; everything else on this list is still yours. Post one line with what you
are on and we hand back anything you want.

## NOW

**Walk the two travel doors.** The code now builds both lintels at **8.00 clear** with a 5.60 wide
opening and a rift with no collider, so a player should pass. Walk both doors at walk speed 16 with
a real character and report stalls, climbs, jumps and clear height. Started 12 Dec 2026.

## NEXT

1. **Walk the well ring and the mine mouth.** `Portal step` is 0.30 with no gap beside it, and the
   mouth reads headroom 7.35. Walk north through the ring, then the whole entry stair: 18 steps at
   1.01 rise / 2.00 run, then 14 at 1.14 / 2.00. Report stalls, climbs, jumps and headroom at three
   points.
2. **The ore grades: one line per node, the letter `I` to `V`.** 23 nodes after the keep and retire
   lists, including W03, and each node's child `Trigger`. Say which letter the word `Star` becomes.
3. **The promenade riser at x 4360, z 894.9.** (Claimed by PARTNER, `plans/BOOFY-CLAIM.md`.)
   `HG_WellmouthWalkways.PromenadeRamp crossing.Solid
   riser`, 309.4 x 12.0 x 3.3, rotated -0.262, bottom -11.93, crosses the shaft and stops a walk 7
   steps into the mine. Reroute the crossing around the shaft, or reshape the riser so it bridges
   the stair with 7.3 clear above it. Do not cut the town stair.
4. **The NPC placement list, old and new coordinates.** Every NPC in the town and both new maps,
   marked fine / badly placed / blocked against the five placement rules (3 studs off a path
   centreline, clear of doorways, stairs, seams and warp plates, 12 studs apart, facing the street,
   one per 120 sq studs), then moved and posted.
5. **The floating parts, structure first.** (Claimed by PARTNER, `plans/BOOFY-CLAIM.md`.) The tier floors with 200 studs of nothing below them:
   4380.0, -68.7, 1060.0; 4384.0, -30.5, 908.0; 4384.0, -68.7, 1028.0; 4396.0, -68.7, 1044.0. Then
   the 17 floating lanterns (worst 4343.6, -95.4, 1158.0), the `Fill` at 4360.0, -94.2, 1140.0 and
   the 383 trail parts.

## Later

These start as NEXT empties, in this order:

1. The rock skirt under the mine entry plate: the plate is solid rock but reads as a floor ending in
   a thin dark seam. A skirt, not pillars. (Claimed by PARTNER, `plans/BOOFY-CLAIM.md`.)
2. The 13 buried seams into a wall a player can stand at: 9 under their own tier or ledge floor
   (`Seam_timber_2, 4, 6, 8, 102, 103, 104`, `Seam_vault_2`, `_12`), 2 under their own shards
   (`_106`, `_108`), 1 under `Pack stone` (`_107`), 1 under `LedgeFloor` (`Seam_10`).
3. `HG_DeepCavern`: 0 parts and five empty folders. It needs to be a hall.
4. A way back up from the deep halls on W02 and W03. Both are drop-only, so a player who drops in is
   stuck. No riser over 2, nothing overhead under 7.3.
5. Creature homes: two spots with coordinates and a floor height for each of the four new creatures,
   and `Humanoid`, `Animator` and `Animate` on every NPC placed.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it.
- **NEXT** holds five, in order. **Later** holds what is queued behind them, so nothing is lost.
- Checked by `python3 scripts/queue_check.py`.
