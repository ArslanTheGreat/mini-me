# Mica

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Common steady mint shard  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Mica seam. One hexagonal mint column rises from a low slate plinth, with three stepped satellite columns and a clear pale core. The compact, orderly columns read as a Common seam before the player is in range.

## Turnaround view

Front shows the 0.9-stud column face and two satellite steps; side shows the 4-degree lean into the host; top shows a three-point triangle around the centre and a 2.4-stud base. No point leaves the 4.8-stud footprint.

## Exploded structural view

Slate plinth, six-sided column, three stepped satellites, base collar, pale core, sparkle emitter and server HP billboard. The light and billboard are outside the mesh silhouette.

## Seven-point numerical build

1. **Overview and bounding box.** 2.40 wide x 4.20 high x 2.40 deep studs; 8 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** plinth 26%, central column 55%, stepped satellites 13%, glow 6%
3. **Complete parts count.** 8 authored parts. Features: six-sided mint column, three stepped satellites, slate plinth, pale core.
4. **Palette and material.** primary #7ADCBE RGB (122, 220, 190); accent #ECFFF4 RGB (236, 255, 244); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one mint core PointLight, 10 studs, brightness 0.9; sparse 5-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **2.40 × 4.20 × 2.40 studs**
- Colours: #7ADCBE; #ECFFF4
- Features: six-sided mint column, three stepped satellites, slate plinth, pale core
- Meshable: `true`

## Collision and LOD

- Collision: plinth and central column collide; the three stepped satellites are non-colliding
- LOD: full columnar cluster under 80 studs; column and plinth at distance
- Pivot: ground contact under the hexagonal column

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
