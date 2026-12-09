# Molten Abyssal Core

**Family:** `place`  **Source roster:** `Deepworks`  **Runtime owner:** `CinderCore.luau`  **Role:** Cinder Descent tier at Y -800  **Meshable:** `no — composition or UI`

## Hero view

Lift-arrival hero of Molten Abyssal Core: six seam lights form a readable ring, two grapple anchors bracket the route and the chamber reads as one room at Y -800.

## Turnaround view

Front, side and top of the chamber; all six seams and both anchors stay inside the authored radius.

## Exploded structural view

Shell, floor, six seams, two anchors, lift pad, landmark and local atmosphere.

## Seven-point numerical build

1. **Overview and bounding box.** 144.00 wide x 40.00 high x 144.00 deep studs; 1 authored parts; source Deepworks; runtime CinderCore.luau.
2. **Proportions.** shell 55%, seams 22%, anchors and lift 15%, light 8%
3. **Complete parts count.** 1 authored parts. Features: chamber shell, six seams, two anchors, lift pad.
4. **Palette and material.** primary #302A28 RGB (48, 42, 40); accent #FF6648 RGB (255, 102, 72); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** six seam colours plus the tier landmark
6. **Moving and articulated assemblies.** lifts are server-owned; the shell is static
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **144.00 × 40.00 × 144.00 studs**
- Colours: #302A28; #FF6648
- Features: chamber shell, six seams, two anchors, lift pad
- Meshable: `false`

## Collision and LOD

- Collision: floor, walls and lift pad collide; seams and anchors own their own collision
- LOD: composition; props own their LOD
- Pivot: lift pad ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
