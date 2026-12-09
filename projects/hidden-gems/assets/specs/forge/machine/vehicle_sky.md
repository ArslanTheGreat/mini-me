# Sky Manta

**Family:** `machine`  **Source roster:** `Vehicles`  **Runtime owner:** `VehicleBay.luau`  **Role:** Sky ferry  **Meshable:** `yes`

## Hero view

Three-quarter front-left of the Sky Manta. A low, wide sky ferry body with the wide wings visible under the chassis and the altitude hold holding the silhouette. The accent bar catches the garage beacon and the driver seat is always visible above the body line.

## Turnaround view

Front 18.0 wide, side 12.0 long, top 18.0 x 12.0; every wheel or thruster touches the authored contact plane.

## Exploded structural view

Chassis, accent bar, cage or canopy, cargo/seat modules, wheels or thrusters, tail light and engine cue.

## Seven-point numerical build

1. **Overview and bounding box.** 18.00 wide x 3.20 high x 12.00 deep studs; 12 authored parts; source Vehicles; runtime VehicleBay.luau.
2. **Proportions.** chassis 52%, wheels or thrusters 24%, cage/cargo 18%, seats/trim 6%
3. **Complete parts count.** 12 authored parts. Features: wide wings, dorsal fin, altitude hold.
4. **Palette and material.** primary #2C3842 RGB (44, 56, 66); accent #FFD678 RGB (255, 214, 120); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one accent bar and one tail light; no reward light
6. **Moving and articulated assemblies.** server physics; wheel or thruster assemblies obey the authored limits
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `vehicle`
- Size: **18.00 × 3.20 × 12.00 studs**
- Colours: #2C3842; #FFD678
- Features: wide wings, dorsal fin, altitude hold
- Meshable: `true`

## Collision and LOD

- Collision: chassis collides; decoration welded and non-colliding
- LOD: full machine under 80 studs; chassis, seat and wheels beyond
- Pivot: chassis centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
