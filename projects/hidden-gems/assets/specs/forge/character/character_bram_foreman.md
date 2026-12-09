# Bram

**Family:** `character`  **Source roster:** `Characters`  **Runtime owner:** `Characters.luau`  **Role:** SHIFT FOREMAN  **Meshable:** `yes`

## Hero view

Three-quarter front of Bram, the quarry shift foreman. The amber lantern and gate coat is the silhouette at 28 studs; the face and accent stay readable without a texture and the held prop never blocks the interaction prompt.

## Turnaround view

Front, side and top of the R6 rig; the coat and prop remain inside a 5.2-stud shoulder box.

## Exploded structural view

Root, torso, head, arms, legs, accent prop, nameplate and idle animation node.

## Seven-point numerical build

1. **Overview and bounding box.** 4.80 wide x 6.20 high x 2.80 deep studs; 18 authored parts; source Characters; runtime Characters.luau.
2. **Proportions.** torso 34%, head 16%, limbs 25%, coat and props 25%
3. **Complete parts count.** 18 authored parts. Features: R6 body, amber lantern and gate coat, nameplate, idle animation.
4. **Palette and material.** primary #705337 RGB (112, 83, 55); accent #FFBE5C RGB (255, 190, 92); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one accent prop light only; nameplate is local UI
6. **Moving and articulated assemblies.** server patrol or idle with default R6 animation
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `character`
- Size: **4.80 × 6.20 × 2.80 studs**
- Colours: #705337; #FFBE5C
- Features: R6 body, amber lantern and gate coat, nameplate, idle animation
- Meshable: `true`

## Collision and LOD

- Collision: non-collidable character parts; anchored root
- LOD: full body under 75 studs; torso and accent beyond
- Pivot: ground contact between the feet

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
