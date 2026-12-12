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

**Held by PARTNER while your board is quiet (above ground only):** the two doors and the well
ring walked, the six ore nodes per map on W02 and W03, and the NPC placement list. They are
written in `plans/BOOFY-CLAIM.md` with what not to touch and when they come back. The mine and
the chibis are parked by the owner and nothing there is claimed by either side. Do not edit the
three held items; everything else above ground on this list is still yours. Post one line with
what you are on and we hand back anything you want.

## NOW

**Walk the two travel doors.** The code now builds both lintels at **8.00 clear** with a 5.60 wide
opening and a rift with no collider, so a player should pass. Walk both doors at walk speed 16 with
a real character and report stalls, climbs, jumps and clear height. Started 12 Dec 2026.

## NEXT

1. **Walk the well ring.** (Claimed by PARTNER, `plans/BOOFY-CLAIM.md`.) `Portal step` is 0.30 with
   no gap beside it. Walk north through the ring and report stalls, climbs, jumps and clear height.
   The mine mouth walk is parked with the rest of the mine.
2. **The ore grades: one line per node, the letter `I` to `V`.** (Claimed by PARTNER,
   `plans/BOOFY-CLAIM.md`, above ground only: the six nodes per map.) 23 nodes after the keep and
   retire lists, including W03, and each node's child `Trigger`. Say which letter `Star` becomes.
3. **The NPC placement list, old and new coordinates.** (Claimed by PARTNER,
   `plans/BOOFY-CLAIM.md`.) Every NPC in the town and both new maps,
   marked fine / badly placed / blocked against the five placement rules (3 studs off a path
   centreline, clear of doorways, stairs, seams and warp plates, 12 studs apart, facing the street,
   one per 120 sq studs), then moved and posted.

## Later

These start as NEXT empties, in this order:

1. Creature homes: two spots with coordinates and a floor height for each of the four new creatures,
   and `Humanoid`, `Animator` and `Animate` on every NPC placed.

## PARKED - chibis, then the mine (owner's word)

**The mine and the chibis are parked by the owner, and nothing here is claimed by either side.**
The mine is parked for very last: no riser, no floating parts, no rock skirt, no seams, no cave
light, no deep halls. The chibis are parked just before the mine, and all card art waits until the
owner sends the new images. `mine-parked` and `chibis-parked` in `docs/STANDING-RULES.md`.

- The mine mouth walk: the entry stair, 18 steps at 1.01 rise / 2.00 run then 14 at 1.14 / 2.00,
  headroom 7.35 at the mouth.
- The promenade riser at x 4360, z 894.9: `HG_WellmouthWalkways.PromenadeRamp crossing.Solid riser`,
  309.4 x 12.0 x 3.3, rotated -0.262, bottom -11.93.
- The floating parts: tier floors at 4380.0, -68.7, 1060.0; 4384.0, -30.5, 908.0; 4384.0, -68.7,
  1028.0; 4396.0, -68.7, 1044.0; the 17 lanterns (worst 4343.6, -95.4, 1158.0); the `Fill` at
  4360.0, -94.2, 1140.0; the 383 trail parts.
- The rock skirt under the mine entry plate.
- The 13 buried seams: 9 under their own tier or ledge floor (`Seam_timber_2, 4, 6, 8, 102, 103,
  104`, `Seam_vault_2`, `_12`), 2 under their own shards (`_106`, `_108`), 1 under `Pack stone`
  (`_107`), 1 under `LedgeFloor` (`Seam_10`).
- `HG_DeepCavern`: 0 parts and five empty folders.
- The ways back up from the deep halls on W02 and W03 (drop-only today).
- The 43 chibis and all card art.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it.
- **NEXT** holds five, in order. **Later** holds what is queued behind them, so nothing is lost.
- Checked by `python3 scripts/queue_check.py`.
