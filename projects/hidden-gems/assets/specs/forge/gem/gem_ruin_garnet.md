# Ruin Garnet

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** drowned archive garnet  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Ruin Garnet seam. Two red arch legs hold a broken lintel and a keystone garnet, with four rubble teeth at the fallen base. The open arch is the silhouette; the keystone is the brightest point.

## Turnaround view

Front shows the full arch opening and four teeth; side shows the 2.6-stud fallen lintel depth; top shows the keystone centred over a 4.8 x 2.6-stud footprint.

## Exploded structural view

Fallen lintel base, two arch legs, broken lintel, keystone garnet, four rubble teeth, core, sparkle emitter and HP billboard. The arch opening is never blocked.

## Seven-point numerical build

1. **Overview and bounding box.** 4.80 wide x 4.40 high x 2.60 deep studs; 13 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** arch legs 38%, keystone 22%, rubble teeth 22%, lintel base 12%, glow 6%
3. **Complete parts count.** 13 authored parts. Features: broken arch, keystone garnet, four rubble teeth, fallen lintel base.
4. **Palette and material.** primary #E15C68 RGB (225, 92, 104); accent #FFC6C4 RGB (255, 198, 196); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one garnet PointLight, 12 studs, brightness 0.9; 4-rate sparkle
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.80 × 4.40 × 2.60 studs**
- Colours: #E15C68; #FFC6C4
- Features: broken arch, keystone garnet, four rubble teeth, fallen lintel base
- Meshable: `true`

## Collision and LOD

- Collision: lintel base and two arch legs collide; keystone and rubble teeth do not
- LOD: full arch under 90 studs; arch legs, keystone and base at distance
- Pivot: ground contact at the fallen lintel centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
