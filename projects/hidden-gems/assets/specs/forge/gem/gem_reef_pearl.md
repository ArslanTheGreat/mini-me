# Sunlit Reef Pearl

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** warm limestone pearl  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Sunlit Reef Pearl seam. A round pearl sits in an open shell cradle with three nacre fins, all on a low limestone base. It is the only orb-first gem in the roster and must not gain a tall central spike.

## Turnaround view

Front shows the pearl above the shell lip; side shows the three nacre fins at different heights; top shows a 3.0-stud shell with the pearl centred and all fins inside the rim.

## Exploded structural view

Limestone base, pearl orb, open shell cradle, three nacre fins, shell hinge, core, sparkle emitter and HP billboard.

## Seven-point numerical build

1. **Overview and bounding box.** 3.00 wide x 3.00 high x 3.00 deep studs; 9 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** pearl orb 42%, shell cradle 30%, nacre fins 18%, base 6%, glow 4%
3. **Complete parts count.** 9 authored parts. Features: pearl orb, open shell cradle, three nacre fins, limestone base.
4. **Palette and material.** primary #FFE5BE RGB (255, 229, 190); accent #FFFAE2 RGB (255, 250, 226); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one warm white PointLight, 12 studs, brightness 0.8; pearl 4-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.00 × 3.00 × 3.00 studs**
- Colours: #FFE5BE; #FFFAE2
- Features: pearl orb, open shell cradle, three nacre fins, limestone base
- Meshable: `true`

## Collision and LOD

- Collision: limestone base and pearl orb collide; shell fins do not
- LOD: full pearl cradle under 80 studs; pearl and base at distance
- Pivot: ground contact below the shell centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
