# Lost Meridian

**Family:** `place`  **Source roster:** `Atlas TERRITORIES`  **Runtime owner:** `WorldMap.luau / HollowLanterns.luau / LostMeridian.luau`  **Role:** ruined gate and deep shaft  **Meshable:** `no — composition or UI`

## Hero view

Gate-arrival hero of Lost Meridian: the landmark gate frames the first seam, the return route stays visible and the territory reads as one authored expedition, not a collection of props.

## Turnaround view

Four cardinal views plus top; the gate, seams and return route stay inside the authored shell.

## Exploded structural view

Shell, gate, seams, lights, path and return marker.

## Seven-point numerical build

1. **Overview and bounding box.** 960.00 wide x 320.00 high x 720.00 deep studs; 1 authored parts; source Atlas TERRITORIES; runtime WorldMap.luau / HollowLanterns.luau / LostMeridian.luau.
2. **Proportions.** shell 58%, gate 24%, seams 10%, light and route 8%
3. **Complete parts count.** 1 authored parts. Features: territory shell, landmark gate, mineable seams, return route.
4. **Palette and material.** primary #40524A RGB (64, 82, 74); accent #FFD66E RGB (255, 214, 110); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** gate and seam accents; no global Lighting ownership
6. **Moving and articulated assemblies.** static; lift or gate state is server-owned
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **960.00 × 320.00 × 720.00 studs**
- Colours: #40524A; #FFD66E
- Features: territory shell, landmark gate, mineable seams, return route
- Meshable: `false`

## Collision and LOD

- Collision: floors, walls, gates and vein hosts collide; decoration does not
- LOD: composition; props own their LOD
- Pivot: arrival gate ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
