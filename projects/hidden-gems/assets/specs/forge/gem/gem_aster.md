# Aster

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Legendary prismatic relic  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Aster seam. A split prism core holds four spectral blades at different angles while a thin ring floats around its waist. The split seam and ring are the read; it must not resolve into one solid crystal.

## Turnaround view

Front shows the split and four blade tips; side shows the ring passing behind the core; top shows a four-blade pinwheel inside a 3.6-stud base, with the ring at 4.2 studs.

## Exploded structural view

Relic base, split prism core, four spectral blades, floating prism ring, core seams, sparkle emitter and HP billboard. The ring floats 0.5 studs off the core and has no collision.

## Seven-point numerical build

1. **Overview and bounding box.** 3.60 wide x 5.00 high x 3.60 deep studs; 12 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** prism core 38%, spectral blades 30%, floating ring 18%, relic base 8%, glow 6%
3. **Complete parts count.** 12 authored parts. Features: split prism core, four spectral blades, floating prism ring, relic base.
4. **Palette and material.** primary #BACEFF RGB (186, 206, 255); accent #E6ECFF RGB (230, 236, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** four colour points inside the prism, 14 studs total, brightness 1.3
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.60 × 5.00 × 3.60 studs**
- Colours: #BACEFF; #E6ECFF
- Features: split prism core, four spectral blades, floating prism ring, relic base
- Meshable: `true`

## Collision and LOD

- Collision: relic base and prism core collide; blades and floating ring do not
- LOD: full prism under 100 studs; core, ring and base at distance
- Pivot: ground contact below the relic base

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
