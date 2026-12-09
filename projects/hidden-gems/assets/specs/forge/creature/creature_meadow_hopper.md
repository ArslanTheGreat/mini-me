# Meadow Hopper

**Family:** `creature`  **Source roster:** `Wildlife`  **Runtime owner:** `Wildlife.luau`  **Role:** Gateway Meadow walker  **Meshable:** `yes`

## Hero view

Three-quarter side view of the Meadow Hopper on its authored orbit. The walker body and the four-leg are the read at 50 studs; the accent stays brighter than the body without becoming a reward beacon.

## Turnaround view

Front, side and top of the Meadow Hopper; the four-leg stays inside the 1.7-scale silhouette.

## Exploded structural view

Body, head, eyes, four-leg, contact limbs or fins, tail and cue node.

## Seven-point numerical build

1. **Overview and bounding box.** 2.38 wide x 1.70 high x 3.06 deep studs; 9 authored parts; source Wildlife; runtime Wildlife.luau.
2. **Proportions.** body 46%, head 16%, limbs or fins 24%, accent detail 14%
3. **Complete parts count.** 9 authored parts. Features: walker, four-leg, accent silhouette, species cue.
4. **Palette and material.** primary #E0CDA6 RGB (224, 205, 166); accent #FFF4D6 RGB (255, 244, 214); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon on the species detail only; no reward emitter
6. **Moving and articulated assemblies.** server-owned deterministic orbit with local bob or flap
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **2.38 × 1.70 × 3.06 studs**
- Colours: #E0CDA6; #FFF4D6
- Features: walker, four-leg, accent silhouette, species cue
- Meshable: `true`

## Collision and LOD

- Collision: none; cosmetic fauna
- LOD: full body under 80 studs; body plus accent beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
