# Magma Heart Diamond

**Family:** `gem`  **Source roster:** `Abyss.ignis_veins`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** magma heart diamond  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Magma Heart Diamond seam. A split geode shell opens around a faceted diamond heart, with four shell teeth and a rock cradle. The opening faces the trail and the heart must be visible without a top-down view.

## Turnaround view

Front shows the open geode mouth and the full heart; side shows the 4.0-stud shell depth and four teeth; top shows the split shell as a rough circle around a 2.0-stud heart.

## Exploded structural view

Rock cradle, split geode shell, four shell teeth, diamond heart, inner light, sparkle emitter and HP billboard. The shell opening is 120 degrees and never closes around the heart.

## Seven-point numerical build

1. **Overview and bounding box.** 4.00 wide x 3.80 high x 4.00 deep studs; 15 authored parts; source Abyss.ignis_veins; runtime AbyssWorld.build_seam.
2. **Proportions.** geode shell 42%, diamond heart 28%, shell teeth 20%, cradle 10%
3. **Complete parts count.** 15 authored parts. Features: split geode shell, inner diamond heart, four shell teeth, rock cradle.
4. **Palette and material.** primary #FF5C40 RGB (255, 92, 64); accent #FFD6AA RGB (255, 214, 170); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one magma PointLight inside the heart, 18 studs, brightness 1.6; 7-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.00 × 3.80 × 4.00 studs**
- Colours: #FF5C40; #FFD6AA
- Features: split geode shell, inner diamond heart, four shell teeth, rock cradle
- Meshable: `true`

## Collision and LOD

- Collision: rock cradle and geode shell collide; the diamond heart is inside the shell and non-colliding
- LOD: full geode under 100 studs; shell, heart and cradle at distance
- Pivot: ground contact at the rock cradle centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
