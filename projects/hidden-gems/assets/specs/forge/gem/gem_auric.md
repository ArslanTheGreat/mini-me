# Auric

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Epic golden sun shaft  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Auric seam. The tallest cluster in the Atlas is one narrow gold sun shaft with six short radiant fins near its crown. The fins stop well short of the tip so the shaft keeps a clean vertical read.

## Turnaround view

Front shows the shaft and three fins per side; side shows the 2.4-stud depth and the crown fins; top shows six fins around a 2.4-stud plinth, none beyond the 3.6-stud fin span.

## Exploded structural view

Gold plinth, sun shaft, six radiant fins, crown collar, sun core, sparkle emitter and HP billboard. The fins are surface plates, not floating parts.

## Seven-point numerical build

1. **Overview and bounding box.** 2.40 wide x 6.00 high x 2.40 deep studs; 11 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** sun shaft 58%, radiant fins 24%, plinth 12%, glow 6%
3. **Complete parts count.** 11 authored parts. Features: tall sun shaft, six radiant fins, gold plinth, sun core.
4. **Palette and material.** primary #FFCD60 RGB (255, 205, 96); accent #FFF4B8 RGB (255, 244, 184); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one gold PointLight, 19 studs, brightness 1.4; radiant 8-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **2.40 × 6.00 × 2.40 studs**
- Colours: #FFCD60; #FFF4B8
- Features: tall sun shaft, six radiant fins, gold plinth, sun core
- Meshable: `true`

## Collision and LOD

- Collision: plinth and sun shaft collide; the six fins are non-colliding
- LOD: full shaft under 110 studs; shaft, crown fins and plinth at distance
- Pivot: ground contact below the sun shaft

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
