# Obsidian Shard

**Family:** `gem`  **Source roster:** `Abyss.ignis_veins`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** black-glass shard  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Obsidian Shard seam. A black-glass shard is split down its front face, exposing a violet inner plane; two small fragments hover just off the shoulders. The split line is the read and must not be covered by the floating pieces.

## Turnaround view

Front shows the full split and both fragments; side shows the 2.8-stud shard profile and the 0.4-stud fragment gap; top shows a narrow split foot and the two fragments at different angles.

## Exploded structural view

Basalt foot, split black shard, violet inner plane, two floating fragments, base collar, core, sparkle emitter and HP billboard. Fragments float 0.4 studs out and have no collision.

## Seven-point numerical build

1. **Overview and bounding box.** 2.80 wide x 4.80 high x 2.80 deep studs; 10 authored parts; source Abyss.ignis_veins; runtime AbyssWorld.build_seam.
2. **Proportions.** split shard 54%, inner plane 10%, floating fragments 18%, basalt foot 12%, glow 6%
3. **Complete parts count.** 10 authored parts. Features: split black shard, violet inner plane, two floating fragments, basalt foot.
4. **Palette and material.** primary #64528C RGB (100, 82, 140); accent #C0A8FF RGB (192, 168, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one violet PointLight in the split, 14 studs, brightness 1.0; 5-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **2.80 × 4.80 × 2.80 studs**
- Colours: #64528C; #C0A8FF
- Features: split black shard, violet inner plane, two floating fragments, basalt foot
- Meshable: `true`

## Collision and LOD

- Collision: basalt foot and split shard collide; the two floating fragments do not
- LOD: full split shard under 90 studs; shard, inner plane and foot at distance
- Pivot: ground contact below the basalt foot

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
