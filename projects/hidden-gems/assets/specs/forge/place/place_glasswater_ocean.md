# Glasswater Deeps

**Family:** `place`  **Source roster:** `ArchipelagoLayout WATER`  **Runtime owner:** `Archipelago.build_ocean / AbyssWorld.build_seabed`  **Role:** 3,980 x 3,980 open ocean  **Meshable:** `no — composition or UI`

## Hero view

Harbor hero looking south: the water is one open plane to the horizon, the ferry float and buoy line frame the route, and the distant volcano is the only hard silhouette. No seam between the old shallow slab and the deep column is visible.

## Turnaround view

Four harbor quadrants plus a top view; every channel is at least 120 studs wide.

## Exploded structural view

Water volume, seabed tiers, shore foam, buoys, reef props, docks and the deep shelf stack.

## Seven-point numerical build

1. **Overview and bounding box.** 3980.00 wide x 1080.00 high x 3980.00 deep studs; 1 authored parts; source ArchipelagoLayout WATER; runtime Archipelago.build_ocean / AbyssWorld.build_seabed.
2. **Proportions.** water volume 70%, seabed 18%, reef and docks 8%, light and weather 4%
3. **Complete parts count.** 1 authored parts. Features: Terrain water, tide lanes, reef shelf, buoys, deep drop.
4. **Palette and material.** primary #2284A0 RGB (34, 132, 160); accent #74F4E0 RGB (116, 244, 224); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** cyan reef lights and buoys; no global Lighting ownership
6. **Moving and articulated assemblies.** waves, current and the ferry or sub on their own sheets
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **3980.00 × 1080.00 × 3980.00 studs**
- Colours: #2284A0; #74F4E0
- Features: Terrain water, tide lanes, reef shelf, buoys, deep drop
- Meshable: `false`

## Collision and LOD

- Collision: Terrain water is swimmable; docks and seabed collide
- LOD: composition; prop-level LOD is owned by the prop sheet
- Pivot: ocean centre at the authored surface

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
