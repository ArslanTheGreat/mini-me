# Selene

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Legendary silver still-pool wreath  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Selene seam. An open silver wreath circles a short still shard above a mirror plinth; eight points float in the gap without closing the ring. The centre must remain visibly lower than the wreath's top arc.

## Turnaround view

Front shows the full open ring and the low centre shard; side shows eight points at two depths; top shows the 5.0-stud wreath with the mirror plinth visible through it.

## Exploded structural view

Mirror plinth, wreath arc, eight floating points, central still shard, ring collar, core, sparkle emitter and HP billboard. Floating points are decorative and have no collision.

## Seven-point numerical build

1. **Overview and bounding box.** 5.00 wide x 4.20 high x 5.00 deep studs; 12 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** wreath arc 36%, floating points 26%, central shard 24%, plinth 8%, glow 6%
3. **Complete parts count.** 12 authored parts. Features: open silver wreath, eight floating points, still central shard, mirror plinth.
4. **Palette and material.** primary #E2EBF5 RGB (226, 235, 245); accent #FFFFFF RGB (255, 255, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one white PointLight, 17 studs, brightness 0.9; still 3-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **5.00 × 4.20 × 5.00 studs**
- Colours: #E2EBF5; #FFFFFF
- Features: open silver wreath, eight floating points, still central shard, mirror plinth
- Meshable: `true`

## Collision and LOD

- Collision: plinth and central shard collide; the wreath and eight points do not
- LOD: full wreath under 90 studs; central shard, plinth and upper arc at distance
- Pivot: ground contact at the mirror plinth centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
