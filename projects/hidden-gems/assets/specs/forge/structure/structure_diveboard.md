# Harbor Dive Board

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** gear tutorial and first dive  **Meshable:** `yes`

## Hero view

Harbour-side three-quarter front of the Harbor Dive Board. A low timber pier runs out over the water, a single dive gantry leans from its end and a brass bell hangs on the warning rail. The depth plaque faces the boardwalk and the gantry is the tallest read.

## Turnaround view

Front shows the pier's 28-stud width and the gantry above the far end; side shows the 18-stud deck depth and the 16-stud gantry height; top shows the pier, bell post and plaque without a second deck.

## Exploded structural view

Pile caps, pier deck, warning rail, dive gantry, bell post, brass bell, depth plaque, ladder, dock cleat and gantry light. No free-reward prompt is part of the mesh.

## Seven-point numerical build

1. **Overview and bounding box.** 28.00 wide x 16.00 high x 18.00 deep studs; 10 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** pier deck 46%, dive gantry 30%, warning rail 14%, bell and light 10%
3. **Complete parts count.** 10 authored parts. Features: timber pier deck, dive gantry, warning rail, brass bell, depth plaque.
4. **Palette and material.** primary #303A40 RGB (48, 58, 64); accent #FFBE5C RGB (255, 190, 92); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one brass bell light at 8 studs and a small gantry lamp; no underwater light
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **28.00 × 16.00 × 18.00 studs**
- Colours: #303A40; #FFBE5C
- Features: timber pier deck, dive gantry, warning rail, brass bell, depth plaque
- Meshable: `true`

## Collision and LOD

- Collision: pier deck, pile caps, rail and gantry collide; bell and plaque do not
- LOD: full board under 70 studs; pier deck, gantry and bell at distance
- Pivot: ground contact at the landward pile cap

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
