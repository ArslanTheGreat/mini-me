# Volcanic Forge

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** Ignis terminal and forgekeeper  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Volcanic Forge. A wide caldera mouth opens behind an anvil terrace, a stone chimney stack carries heat upward and the Ignis terminal faces the dock. The anvil and terminal sit in front of the glow so the working surface is never silhouetted.

## Turnaround view

Front shows the anvil terrace, terminal and quench trough; side shows the 40-stud caldera depth and chimney height; top shows the open caldera mouth, anvil and terminal around a 46 x 40-stud footprint.

## Exploded structural view

Caldera mouth, anvil terrace, anvil, chimney stack, Ignis terminal, quench trough, heat baffles, tool rack, forge sign and two work lights. The terminal is one server-owned prompt surface.

## Seven-point numerical build

1. **Overview and bounding box.** 46.00 wide x 34.00 high x 40.00 deep studs; 20 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** caldera mouth 34%, anvil terrace 22%, chimney stack 18%, terminal 12%, quench trough 8%, glow 6%
3. **Complete parts count.** 20 authored parts. Features: caldera mouth, anvil terrace, chimney stack, Ignis terminal, quench trough.
4. **Palette and material.** primary #2C2826 RGB (44, 40, 38); accent #FF8448 RGB (255, 132, 72); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one broad caldera ember light, two work lights and a terminal screen; no free reward
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **46.00 × 34.00 × 40.00 studs**
- Colours: #2C2826; #FF8448
- Features: caldera mouth, anvil terrace, chimney stack, Ignis terminal, quench trough
- Meshable: `true`

## Collision and LOD

- Collision: caldera rim, terrace, anvil, chimney and terminal collide; heat glow and tool rack do not
- LOD: full forge under 150 studs; caldera rim, anvil and terminal at distance
- Pivot: ground contact at the anvil-terrace centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
