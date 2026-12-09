# Dune Buggy

**Family:** `machine`  **Source roster:** `Vehicles`  **Runtime owner:** `VehicleBay.luau`  **Role:** Surface scout  **Meshable:** `yes`

## Hero view

Three-quarter front-left of the Dune Buggy. A low, wide surface scout body with the four sprung wheels visible under the chassis and the cargo rack holding the silhouette. The accent bar catches the garage beacon and the driver seat is always visible above the body line.

## Turnaround view

Front 8.2 wide, side 12.0 long, top 8.2 x 12.0; every wheel or thruster touches the authored contact plane.

## Exploded structural view

Chassis, accent bar, cage or canopy, cargo/seat modules, wheels or thrusters, tail light and engine cue.

## Seven-point numerical build

1. **Overview and bounding box.** 8.20 wide x 4.40 high x 12.00 deep studs; 12 authored parts; source Vehicles; runtime VehicleBay.luau.
2. **Proportions.** chassis 52%, wheels or thrusters 24%, cage/cargo 18%, seats/trim 6%
3. **Complete parts count.** 12 authored parts. Features: four sprung wheels, roll cage, cargo rack.
4. **Palette and material.** primary #2C3842 RGB (44, 56, 66); accent #FFBE5C RGB (255, 190, 92); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one accent bar and one tail light; no reward light
6. **Moving and articulated assemblies.** server physics; wheel or thruster assemblies obey the authored limits
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `vehicle`
- Size: **8.20 × 4.40 × 12.00 studs**
- Colours: #2C3842; #FFBE5C
- Features: four sprung wheels, roll cage, cargo rack
- Meshable: `true`

## Collision and LOD

- Collision: chassis collides; decoration welded and non-colliding
- LOD: full machine under 80 studs; chassis, seat and wheels beyond
- Pivot: chassis centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
