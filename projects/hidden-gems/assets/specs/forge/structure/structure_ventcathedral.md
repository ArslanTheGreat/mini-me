# Vent Cathedral

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** abyssal landmark and opal seam  **Meshable:** `yes`

## Hero view

Three-quarter front of the Vent Cathedral. Four rib buttresses frame a tall vent spire, a rose-shaped vent window glows above the altar ring and two low side chapels widen the base. It is the largest marine structure and must read as a place of worship built around a live vent.

## Turnaround view

Front shows the rose window, altar ring and both chapels; side shows the buttress depth and the 48-stud spire; top shows the cross-shaped plan inside a 52-stud footprint with the vent mouth open at the centre.

## Exploded structural view

Vent mouth, altar ring, four rib buttresses, central spire, rose vent window, two side chapels, roof ribs, processional steps and vent light. The vent mouth stays an open shaft.

## Seven-point numerical build

1. **Overview and bounding box.** 52.00 wide x 48.00 high x 52.00 deep studs; 24 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** rib buttresses 30%, vent spire 26%, rose window 14%, side chapels 16%, altar ring 8%, glow 6%
3. **Complete parts count.** 24 authored parts. Features: rib buttresses, vent spire, rose vent window, altar ring, two side chapels.
4. **Palette and material.** primary #30282A RGB (48, 40, 42); accent #FF8454 RGB (255, 132, 84); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one orange vent light up the spire and a rose-window glow; two chapel lamps stay local
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **52.00 × 48.00 × 52.00 studs**
- Colours: #30282A; #FF8454
- Features: rib buttresses, vent spire, rose vent window, altar ring, two side chapels
- Meshable: `true`

## Collision and LOD

- Collision: altar, buttresses, chapels, steps and spire collide; rose window and lamps do not
- LOD: full cathedral under 180 studs; spire, rose window and altar at distance
- Pivot: ground contact at the altar-ring centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
