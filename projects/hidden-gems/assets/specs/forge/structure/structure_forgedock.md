# Forge Dock

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** volcano arrival and forge route  **Meshable:** `yes`

## Hero view

Three-quarter front-left of the Forge Dock. A basalt quay runs along a narrow lava channel, an ore crane reaches over the water and three bollards hold the approach edge. The channel bisects the deck and must stay visibly open between the quay and forge steps.

## Turnaround view

Front shows the 36-stud quay and three bollards; side shows the 46-stud length and the crane overhang; top shows the channel cutting the deck and the forge sign at the inland end.

## Exploded structural view

Basalt quay, edge steps, ore crane, crane bucket, lava channel, three mooring bollards, forge sign, quench trough and dock lamp.

## Seven-point numerical build

1. **Overview and bounding box.** 36.00 wide x 18.00 high x 46.00 deep studs; 14 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** basalt quay 42%, ore crane 26%, lava channel 16%, bollards 8%, sign 8%
3. **Complete parts count.** 14 authored parts. Features: basalt quay, ore crane, lava channel, mooring bollards, forge sign.
4. **Palette and material.** primary #302A26 RGB (48, 42, 38); accent #FFAE5C RGB (255, 174, 92); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one forge-sign ember glow and a low lava-channel light; no free reward light
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **36.00 × 18.00 × 46.00 studs**
- Colours: #302A26; #FFAE5C
- Features: basalt quay, ore crane, lava channel, mooring bollards, forge sign
- Meshable: `true`

## Collision and LOD

- Collision: quay, steps, crane base, bollards and trough collide; lava channel is a hazard surface
- LOD: full dock under 100 studs; quay, crane and sign at distance
- Pivot: ground contact at the quay centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
