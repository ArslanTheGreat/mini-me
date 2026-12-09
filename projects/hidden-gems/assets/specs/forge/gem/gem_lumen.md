# Lumen

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Common pale calcite lamp  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Lumen seam. A pale calcite lantern hangs inside an open four-post cage above a low lamp base; four small points catch the rim. The open gaps keep it a lantern, not a solid pillar.

## Turnaround view

Front shows the open cage and hanging points; side shows the lantern depth and the 0.3-stud rim clearance; top shows four posts around the bright core and a 2.8-stud base.

## Exploded structural view

Lamp base, four cage posts, lantern crystal, four hanging points, rim collar, pale core, sparkle emitter and HP billboard.

## Seven-point numerical build

1. **Overview and bounding box.** 2.80 wide x 3.80 high x 2.80 deep studs; 9 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** lantern body 44%, hanging points 24%, cage 20%, lamp base 8%, glow 4%
3. **Complete parts count.** 9 authored parts. Features: pale lantern crystal, four hanging points, open calcite cage, low lamp base.
4. **Palette and material.** primary #96ECD6 RGB (150, 236, 214); accent #E8FFF8 RGB (232, 255, 248); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one pale cyan PointLight, 12 studs, brightness 1.1; lantern sparkle rate 4
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **2.80 × 3.80 × 2.80 studs**
- Colours: #96ECD6; #E8FFF8
- Features: pale lantern crystal, four hanging points, open calcite cage, low lamp base
- Meshable: `true`

## Collision and LOD

- Collision: lamp base and lantern body collide; cage posts and hanging points are non-colliding
- LOD: full lantern under 70 studs; lantern and base at distance
- Pivot: ground contact below the lamp base

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
