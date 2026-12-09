# Lake Glimmerfish

**Family:** `creature`  **Source roster:** `Wildlife`  **Runtime owner:** `Wildlife.luau`  **Role:** Sunken Lake swimmer  **Meshable:** `yes`

## Hero view

Three-quarter side view of the Lake Glimmerfish on its authored orbit. The swimmer body and the fin are the read at 50 studs; the accent stays brighter than the body without becoming a reward beacon.

## Turnaround view

Front, side and top of the Lake Glimmerfish; the fin stays inside the 1.0-scale silhouette.

## Exploded structural view

Body, head, eyes, fin, contact limbs or fins, tail and cue node.

## Seven-point numerical build

1. **Overview and bounding box.** 1.40 wide x 1.00 high x 1.80 deep studs; 7 authored parts; source Wildlife; runtime Wildlife.luau.
2. **Proportions.** body 46%, head 16%, limbs or fins 24%, accent detail 14%
3. **Complete parts count.** 7 authored parts. Features: swimmer, fin, accent silhouette, species cue.
4. **Palette and material.** primary #6EE8E0 RGB (110, 232, 224); accent #D2FFF4 RGB (210, 255, 244); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon on the species detail only; no reward emitter
6. **Moving and articulated assemblies.** server-owned deterministic orbit with local bob or flap
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **1.40 × 1.00 × 1.80 studs**
- Colours: #6EE8E0; #D2FFF4
- Features: swimmer, fin, accent silhouette, species cue
- Meshable: `true`

## Collision and LOD

- Collision: none; cosmetic fauna
- LOD: full body under 80 studs; body plus accent beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
