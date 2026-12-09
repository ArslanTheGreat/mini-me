# Amara

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Epic amethyst bloom  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Amara seam. Six amethyst petal shards open around a central spire on a radial ring base. The flower reads from the trail through its even six-fold rhythm, and the centre stays the tallest point.

## Turnaround view

Front shows three petal tips and the centre spire; side repeats three tips at a different angle; top shows all six petals and the open ring base inside a 4.6-stud footprint.

## Exploded structural view

Radial ring base, six petal shards, central spire, blossom collar, core, sparkle emitter and HP billboard. Petals hinge at the ring and never cover the interaction face.

## Seven-point numerical build

1. **Overview and bounding box.** 4.60 wide x 4.80 high x 4.60 deep studs; 14 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** petal shards 40%, central spire 28%, ring base 24%, glow 8%
3. **Complete parts count.** 14 authored parts. Features: six petal shards, central amethyst spire, radial ring base, blossom core.
4. **Palette and material.** primary #D280FF RGB (210, 128, 255); accent #F2DAFF RGB (242, 218, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one amethyst PointLight, 16 studs, brightness 1.2; blossom sparkle rate 7
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.60 × 4.80 × 4.60 studs**
- Colours: #D280FF; #F2DAFF
- Features: six petal shards, central amethyst spire, radial ring base, blossom core
- Meshable: `true`

## Collision and LOD

- Collision: ring base and central spire collide; the six petals are non-colliding
- LOD: full blossom under 100 studs; central spire and ring base at distance
- Pivot: ground contact at the blossom centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
