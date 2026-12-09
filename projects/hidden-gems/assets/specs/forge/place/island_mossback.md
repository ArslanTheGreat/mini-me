# Mossback Highlands

**Family:** `place`  **Source roster:** `ArchipelagoLayout`  **Runtime owner:** `Archipelago.luau`  **Role:** full-size archipelago island  **Meshable:** `no — composition or UI`

## Hero view

Harbor eye-level hero of Mossback Highlands: its landmark (colonnade, stones, pines) sits on the centre line, the 860-stud shell reads as one island and the shore never merges with a neighbour. The Hero view is the world composition, not one mesh.

## Turnaround view

Four 90-degree harbor views plus a top view; the dock and landmark stay inside the 430-stud radius.

## Exploded structural view

Terrain shell, shore ring, landmark, paths, scatter layers, dock and local atmosphere.

## Seven-point numerical build

1. **Overview and bounding box.** 860.00 wide x 40.00 high x 860.00 deep studs; 1 authored parts; source ArchipelagoLayout; runtime Archipelago.luau.
2. **Proportions.** terrain 62%, landmark 20%, paths 10%, light and atmosphere 8%
3. **Complete parts count.** 1 authored parts. Features: terrain shell, landmark, colonnade, stones, pines, shore, docks.
4. **Palette and material.** primary #649C5C RGB (100, 156, 92); accent #76C47E RGB (118, 196, 126); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** zone landmark and shore lights only; no global Lighting ownership
6. **Moving and articulated assemblies.** static; wildlife and vehicles move on their own sheets
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **860.00 × 40.00 × 860.00 studs**
- Colours: #649C5C; #76C47E
- Features: terrain shell, landmark, colonnade, stones, pines, shore, docks
- Meshable: `false`

## Collision and LOD

- Collision: terrain, cliffs and landmark floors collide; scatter does not
- LOD: composition; each prop owns its own LOD
- Pivot: island centre at water level

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
