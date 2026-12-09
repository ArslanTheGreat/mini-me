# Halcyon

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Legendary golden calm light  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Halcyon seam. Six gold points form a low crown on a broad ceremonial plinth, with four bands joining them into one ring. The wide crown is readable from above and cannot be mistaken for a vertical spike.

## Turnaround view

Front shows the six-point crown edge; side shows the same low ring without a tall centre; top shows the complete 4.4-stud crown and open middle around the core.

## Exploded structural view

Broad plinth, six crown points, four crown bands, central sun core, ring light, sparkle emitter and HP billboard. The plinth stays wider than the crown.

## Seven-point numerical build

1. **Overview and bounding box.** 4.40 wide x 4.00 high x 4.40 deep studs; 13 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** crown points 40%, crown bands 22%, plinth 28%, glow 10%
3. **Complete parts count.** 13 authored parts. Features: six-point gold crown, four crown bands, broad ceremonial plinth, sun core.
4. **Palette and material.** primary #FFD66E RGB (255, 214, 110); accent #FFF8CA RGB (255, 248, 202); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one gold PointLight, 18 studs, brightness 1.3; slow 4-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.40 × 4.00 × 4.40 studs**
- Colours: #FFD66E; #FFF8CA
- Features: six-point gold crown, four crown bands, broad ceremonial plinth, sun core
- Meshable: `true`

## Collision and LOD

- Collision: plinth and crown ring collide; the six points are non-colliding
- LOD: full crown under 100 studs; plinth and crown ring at distance
- Pivot: ground contact at the plinth centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
