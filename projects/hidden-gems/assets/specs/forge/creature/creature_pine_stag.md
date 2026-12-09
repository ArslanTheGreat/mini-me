# Pine Stag

**Family:** `creature`  **Source roster:** `Wildlife`  **Runtime owner:** `Wildlife.luau`  **Role:** Whispering Pines walker  **Meshable:** `yes`

## Hero view

Three-quarter side view of the Pine Stag on its authored orbit. The walker body and the antler are the read at 50 studs; the accent stays brighter than the body without becoming a reward beacon.

## Turnaround view

Front, side and top of the Pine Stag; the antler stays inside the 3.1-scale silhouette.

## Exploded structural view

Body, head, eyes, antler, contact limbs or fins, tail and cue node.

## Seven-point numerical build

1. **Overview and bounding box.** 4.34 wide x 3.10 high x 5.58 deep studs; 9 authored parts; source Wildlife; runtime Wildlife.luau.
2. **Proportions.** body 46%, head 16%, limbs or fins 24%, accent detail 14%
3. **Complete parts count.** 9 authored parts. Features: walker, antler, accent silhouette, species cue.
4. **Palette and material.** primary #714F39 RGB (113, 79, 57); accent #C69E6A RGB (198, 158, 106); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon on the species detail only; no reward emitter
6. **Moving and articulated assemblies.** server-owned deterministic orbit with local bob or flap
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **4.34 × 3.10 × 5.58 studs**
- Colours: #714F39; #C69E6A
- Features: walker, antler, accent silhouette, species cue
- Meshable: `true`

## Collision and LOD

- Collision: none; cosmetic fauna
- LOD: full body under 80 studs; body plus accent beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
