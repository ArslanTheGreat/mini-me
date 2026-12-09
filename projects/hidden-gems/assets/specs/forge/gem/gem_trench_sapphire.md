# Trench Sapphire

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** black-water sapphire  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Trench Sapphire seam. A single narrow blue spear climbs from a small plinth, with two barbs near the lower third. It is the thinnest and tallest marine cluster; the barbs keep it from reading as a plain needle.

## Turnaround view

Front shows the spear and both barbs; side shows the 1.8-stud square profile; top shows a 1.8-stud plinth with the spear tip centred and both barbs inside the 3.2-stud lower span.

## Exploded structural view

Narrow plinth, sapphire spear, two barb shards, barb collar, spear core, sparkle emitter and HP billboard. The tip is a single bevel, not a second point.

## Seven-point numerical build

1. **Overview and bounding box.** 1.80 wide x 6.20 high x 1.80 deep studs; 8 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** spear shaft 64%, barbs 18%, plinth 12%, glow 6%
3. **Complete parts count.** 8 authored parts. Features: black-water spear, two barb shards, narrow plinth, sapphire core.
4. **Palette and material.** primary #3A78FF RGB (58, 120, 255); accent #C2DCFF RGB (194, 220, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one deep blue PointLight, 11 studs, brightness 1.2; 3-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **1.80 × 6.20 × 1.80 studs**
- Colours: #3A78FF; #C2DCFF
- Features: black-water spear, two barb shards, narrow plinth, sapphire core
- Meshable: `true`

## Collision and LOD

- Collision: narrow plinth and sapphire spear collide; the two barbs do not
- LOD: full spear under 100 studs; spear and plinth at distance
- Pivot: ground contact below the narrow plinth

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
