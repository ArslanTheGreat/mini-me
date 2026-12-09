# Ignis Ruby

**Family:** `gem`  **Source roster:** `Abyss.ignis_veins`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** caldera ruby  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Ignis Ruby seam. A tall ruby flame grows from a basalt throat with three lava tongues wrapped around its lower half. The crown is one bright split tip, not a second crystal, and the forge light must catch the throat.

## Turnaround view

Front shows the three tongues at different heights; side shows the 3.4-stud throat and the crown split; top shows three tongues around a 3.4-stud throat with the ruby tip centred.

## Exploded structural view

Basalt throat, caldera flame, three lava tongues, ruby crown, throat collar, core, sparkle emitters and HP billboard. The tongues are surface ridges with no collision.

## Seven-point numerical build

1. **Overview and bounding box.** 3.40 wide x 6.00 high x 3.40 deep studs; 12 authored parts; source Abyss.ignis_veins; runtime AbyssWorld.build_seam.
2. **Proportions.** caldera flame 46%, lava tongues 24%, basalt throat 18%, crown 6%, glow 6%
3. **Complete parts count.** 12 authored parts. Features: caldera flame, three lava tongues, basalt throat, ruby crown.
4. **Palette and material.** primary #FF743A RGB (255, 116, 58); accent #FFE0A0 RGB (255, 224, 160); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one ruby PointLight, 17 studs, brightness 1.5; lava 10-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.40 × 6.00 × 3.40 studs**
- Colours: #FF743A; #FFE0A0
- Features: caldera flame, three lava tongues, basalt throat, ruby crown
- Meshable: `true`

## Collision and LOD

- Collision: basalt throat and caldera flame collide; the three tongues and crown do not
- LOD: full flame under 110 studs; flame, throat and crown at distance
- Pivot: ground contact at the basalt throat

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
