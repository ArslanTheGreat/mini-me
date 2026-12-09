# Juno

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Rare jade chisel  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Juno seam. One narrow jade chisel leans forward from a cut-stone base, with a single green flank shard on its left. The flat chisel edge, not a point, is the top read.

## Turnaround view

Front shows the flat chisel edge and thin profile; side shows the 12-degree working lean; top shows a 2.2 x 1.8-stud base with the flank shard outside the blade but inside the footprint.

## Exploded structural view

Cut base, jade chisel, flank shard, chisel collar, cutting edge, core, sparkle emitter and HP billboard. The edge is a bevel, not a second mesh.

## Seven-point numerical build

1. **Overview and bounding box.** 2.20 wide x 4.40 high x 1.80 deep studs; 8 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** chisel blade 58%, flank shard 20%, cut base 17%, glow 5%
3. **Complete parts count.** 8 authored parts. Features: single jade chisel, green flank shard, cut stone base, chisel core.
4. **Palette and material.** primary #60DCAA RGB (96, 220, 170); accent #D2FFE4 RGB (210, 255, 228); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one jade PointLight, 10 studs, brightness 0.9; 4-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **2.20 × 4.40 × 1.80 studs**
- Colours: #60DCAA; #D2FFE4
- Features: single jade chisel, green flank shard, cut stone base, chisel core
- Meshable: `true`

## Collision and LOD

- Collision: cut base and chisel blade collide; the flank shard does not
- LOD: full chisel under 80 studs; blade and base at distance
- Pivot: ground contact below the cut base

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
