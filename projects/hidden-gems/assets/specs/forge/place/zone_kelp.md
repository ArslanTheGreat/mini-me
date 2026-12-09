# Giant Kelp Forest

**Family:** `place`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** abyssal depth band  **Meshable:** `no — composition or UI`

## Hero view

Three-quarter descent view of Giant Kelp Forest. The landmark and two seam lights read against the giant kelp forest shelf; the band has a floor, a ceiling of water and a clear route from the one above. It is a place, not a prop.

## Turnaround view

Front, side and top of the 460 x 460 shelf; both seams sit above the shelf and inside the band.

## Exploded structural view

Shelf, landmark marker, seam host ledges, local fog, sound bed and route markers.

## Seven-point numerical build

1. **Overview and bounding box.** 460.00 wide x 300.00 high x 460.00 deep studs; 1 authored parts; source Abyss ZONES; runtime AbyssWorld.luau.
2. **Proportions.** rock shelf 55%, landmark 20%, seams 15%, fog and route 10%
3. **Complete parts count.** 1 authored parts. Features: rock shelf, landmark, two seams, local fog.
4. **Palette and material.** primary #242A30 RGB (36, 42, 48); accent #7ED686 RGB (126, 214, 134); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** two seam colours and one landmark light
6. **Moving and articulated assemblies.** static zone; local fog drifts and light pulses
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **460.00 × 300.00 × 460.00 studs**
- Colours: #242A30; #7ED686
- Features: rock shelf, landmark, two seams, local fog
- Meshable: `false`

## Collision and LOD

- Collision: shelf and host rocks collide; marker and rays do not
- LOD: composition; seam and prop LOD is owned by their sheets
- Pivot: zone landmark ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
