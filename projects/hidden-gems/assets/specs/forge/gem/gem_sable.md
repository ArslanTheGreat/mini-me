# Sable

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Rare violet dark-reader  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Sable seam. Two dark violet blades cross above a narrow black spar, and two needle shards frame the intersection. The crossed negative space is the read from the trail; it must stay open, never filled into one lump.

## Turnaround view

Front shows the X of the twin blades; side shows the 2.0-stud depth and the spar behind the front blade; top shows a 38-degree crossing angle inside a 3.4 x 2.0-stud base. Both needles sit inside the footprint.

## Exploded structural view

Violet pedestal, black spar, front blade, rear blade, left needle, right needle, crossing collar, core, sparkle emitter and HP billboard.

## Seven-point numerical build

1. **Overview and bounding box.** 3.40 wide x 5.20 high x 2.00 deep studs; 10 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** crossed blades 58%, pedestal 24%, needle shards 12%, glow 6%
3. **Complete parts count.** 10 authored parts. Features: twin crossed blades, black spar, two needle shards, violet pedestal.
4. **Palette and material.** primary #AA80FF RGB (170, 128, 255); accent #ECE0FF RGB (236, 224, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one violet core PointLight, 13 studs, brightness 1.0; 6-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.40 × 5.20 × 2.00 studs**
- Colours: #AA80FF; #ECE0FF
- Features: twin crossed blades, black spar, two needle shards, violet pedestal
- Meshable: `true`

## Collision and LOD

- Collision: pedestal and spar collide; the crossed blades and needles are non-colliding
- LOD: full crossed silhouette under 90 studs; front blade and pedestal at distance
- Pivot: ground contact below the crossing collar

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
