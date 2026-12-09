# Petra

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Common garnet ruin helm  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Petra seam. A broad helmet ridge sits over two cheek shards and a short chin spar, all on a garnet plinth. The face-like negative space is the read; the ridge is wider than it is tall.

## Turnaround view

Front shows the ridge, two cheeks and chin gap; side shows the 2.4-stud helmet depth; top shows a rounded ridge inside a 3.2 x 2.4-stud base.

## Exploded structural view

Garnet plinth, helmet ridge, left cheek, right cheek, chin spar, brow collar, core, sparkle emitter and HP billboard. The chin gap stays open.

## Seven-point numerical build

1. **Overview and bounding box.** 3.20 wide x 3.60 high x 2.40 deep studs; 10 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** helmet ridge 38%, cheek shards 26%, chin spar 18%, plinth 12%, glow 6%
3. **Complete parts count.** 10 authored parts. Features: helmet ridge, two cheek shards, chin spar, garnet plinth.
4. **Palette and material.** primary #C65C68 RGB (198, 92, 104); accent #FFCEC8 RGB (255, 206, 200); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one garnet PointLight, 11 studs, brightness 0.8; 5-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.20 × 3.60 × 2.40 studs**
- Colours: #C65C68; #FFCEC8
- Features: helmet ridge, two cheek shards, chin spar, garnet plinth
- Meshable: `true`

## Collision and LOD

- Collision: plinth and helmet ridge collide; cheek shards and chin spar do not
- LOD: full helm under 80 studs; ridge, chin and plinth at distance
- Pivot: ground contact below the chin spar

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
