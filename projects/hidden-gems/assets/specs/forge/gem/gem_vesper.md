# Vesper

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Rare fluorite veil  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Vesper seam. Five slanted fluorite shards open like a hand fan, joined by a thin violet membrane. The fan is broad but shallow, and the veiled core sits behind the middle shard rather than on top.

## Turnaround view

Front shows all five fan tips at different heights; side shows only the 2.0-stud membrane depth; top shows a 74-degree fan opening from a split 4.8-stud base.

## Exploded structural view

Split base, five fan shards, membrane, core housing, veiled core, sparkle emitter and HP billboard. The membrane is additive and does not add collision.

## Seven-point numerical build

1. **Overview and bounding box.** 4.80 wide x 4.40 high x 2.00 deep studs; 12 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** fan shards 48%, veil membrane 28%, split base 18%, glow 6%
3. **Complete parts count.** 12 authored parts. Features: five-shard veil fan, thin fluorite membrane, split base, veiled core.
4. **Palette and material.** primary #A684FF RGB (166, 132, 255); accent #E0D6FF RGB (224, 214, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one violet PointLight, 13 studs, brightness 0.9; 5-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.80 × 4.40 × 2.00 studs**
- Colours: #A684FF; #E0D6FF
- Features: five-shard veil fan, thin fluorite membrane, split base, veiled core
- Meshable: `true`

## Collision and LOD

- Collision: split base and centre shard collide; the four outer shards and membrane do not
- LOD: full fan under 90 studs; centre shard, base and membrane at distance
- Pivot: ground contact at the fan hinge

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
