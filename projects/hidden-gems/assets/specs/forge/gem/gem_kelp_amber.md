# Kelp Amber

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** ribbon-forest amber  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Kelp Amber seam. One amber ribbon twists upward in a loose S, with two dark kelp tassels hanging from a driftwood base. The ribbon's open curve is the read at 50 studs.

## Turnaround view

Front shows the full S curve and both tassels; side shows the 2.2-stud ribbon depth; top shows a narrow 3.8 x 2.2-stud driftwood base with the ribbon centred.

## Exploded structural view

Driftwood base, amber ribbon, two kelp tassels, ribbon collar, amber core, sparkle emitter and HP billboard. Tassels are soft decoration and do not collide.

## Seven-point numerical build

1. **Overview and bounding box.** 3.80 wide x 5.00 high x 2.20 deep studs; 10 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** amber ribbon 52%, kelp tassels 22%, driftwood base 20%, glow 6%
3. **Complete parts count.** 10 authored parts. Features: twisted amber ribbon, two kelp tassels, driftwood base, amber core.
4. **Palette and material.** primary #F3BA5E RGB (243, 186, 94); accent #FFE49A RGB (255, 228, 154); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one amber PointLight, 13 studs, brightness 1.0; 6-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.80 × 5.00 × 2.20 studs**
- Colours: #F3BA5E; #FFE49A
- Features: twisted amber ribbon, two kelp tassels, driftwood base, amber core
- Meshable: `true`

## Collision and LOD

- Collision: driftwood base and amber ribbon collide; the two tassels do not
- LOD: full ribbon under 90 studs; ribbon, base and one tassel at distance
- Pivot: ground contact below the driftwood base

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
