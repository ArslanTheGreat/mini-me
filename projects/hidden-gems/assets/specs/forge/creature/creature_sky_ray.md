# Sky Ray

**Family:** `creature`  **Source roster:** `Wildlife`  **Runtime owner:** `Wildlife.luau`  **Role:** Skyreach flyer  **Meshable:** `yes`

## Hero view

Three-quarter side view of the Sky Ray on its authored orbit. The flyer body and the wing are the read at 50 studs; the accent stays brighter than the body without becoming a reward beacon.

## Turnaround view

Front, side and top of the Sky Ray; the wing stays inside the 3.8-scale silhouette.

## Exploded structural view

Body, head, eyes, wing, contact limbs or fins, tail and cue node.

## Seven-point numerical build

1. **Overview and bounding box.** 5.32 wide x 3.80 high x 6.84 deep studs; 7 authored parts; source Wildlife; runtime Wildlife.luau.
2. **Proportions.** body 46%, head 16%, limbs or fins 24%, accent detail 14%
3. **Complete parts count.** 7 authored parts. Features: flyer, wing, accent silhouette, species cue.
4. **Palette and material.** primary #F6CD6C RGB (246, 205, 108); accent #FFF2BC RGB (255, 242, 188); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon on the species detail only; no reward emitter
6. **Moving and articulated assemblies.** server-owned deterministic orbit with local bob or flap
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **5.32 × 3.80 × 6.84 studs**
- Colours: #F6CD6C; #FFF2BC
- Features: flyer, wing, accent silhouette, species cue
- Meshable: `true`

## Collision and LOD

- Collision: none; cosmetic fauna
- LOD: full body under 80 studs; body plus accent beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
