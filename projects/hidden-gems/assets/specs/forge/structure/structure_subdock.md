# Glasswing Sub Dock

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** submersible summon  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Glasswing Sub Dock. Two open cradle rails run under a shallow canopy, with a compact crane at the head and a cyan docking light at the mouth. The empty water slot between the rails is the interaction read.

## Turnaround view

Front shows the open centre slot and both rails; side shows the 30-stud rail run and crane arm; top shows the canopy over two parallel rails and the fuel line along the outer edge.

## Exploded structural view

Cradle rails, base pads, sub crane, canopy, fuel line, docking light, steps, mooring clamps and control pedestal. The sub itself is a separate asset.

## Seven-point numerical build

1. **Overview and bounding box.** 44.00 wide x 20.00 high x 30.00 deep studs; 16 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** cradle rails 40%, sub crane 24%, canopy 18%, fuel line 10%, docking light 8%
3. **Complete parts count.** 16 authored parts. Features: twin cradle rails, sub crane, canopy, fuel line, docking light.
4. **Palette and material.** primary #2C3A48 RGB (44, 58, 72); accent #60EEE0 RGB (96, 238, 224); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one cyan docking light and a small control pedestal screen; no light inside the empty slot
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **44.00 × 20.00 × 30.00 studs**
- Colours: #2C3A48; #60EEE0
- Features: twin cradle rails, sub crane, canopy, fuel line, docking light
- Meshable: `true`

## Collision and LOD

- Collision: rails, base pads, canopy posts and control pedestal collide; water slot stays open
- LOD: full dock under 100 studs; rails, canopy and docking light at distance
- Pivot: ground contact at the cradle centreline

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
