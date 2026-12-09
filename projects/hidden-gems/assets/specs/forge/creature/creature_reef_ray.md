# Reef Ray

**Family:** `creature`  **Source roster:** `Wildlife`  **Runtime owner:** `Wildlife.luau`  **Role:** Glasswater Deeps swimmer  **Meshable:** `yes`

## Hero view

Three-quarter side view of the Reef Ray on its authored orbit. The swimmer body and the wing-fin are the read at 50 studs; the accent stays brighter than the body without becoming a reward beacon.

## Turnaround view

Front, side and top of the Reef Ray; the wing-fin stays inside the 2.4-scale silhouette.

## Exploded structural view

Body, head, eyes, wing-fin, contact limbs or fins, tail and cue node.

## Seven-point numerical build

1. **Overview and bounding box.** 3.36 wide x 2.40 high x 4.32 deep studs; 7 authored parts; source Wildlife; runtime Wildlife.luau.
2. **Proportions.** body 46%, head 16%, limbs or fins 24%, accent detail 14%
3. **Complete parts count.** 7 authored parts. Features: swimmer, wing-fin, accent silhouette, species cue.
4. **Palette and material.** primary #A47EF4 RGB (164, 126, 244); accent #F4D6FF RGB (244, 214, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon on the species detail only; no reward emitter
6. **Moving and articulated assemblies.** server-owned deterministic orbit with local bob or flap
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **3.36 × 2.40 × 4.32 studs**
- Colours: #A47EF4; #F4D6FF
- Features: swimmer, wing-fin, accent silhouette, species cue
- Meshable: `true`

## Collision and LOD

- Collision: none; cosmetic fauna
- LOD: full body under 80 studs; body plus accent beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
