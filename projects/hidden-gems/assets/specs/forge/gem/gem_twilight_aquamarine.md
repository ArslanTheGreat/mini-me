# Twilight Aquamarine

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** indigo cliff crystal  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Twilight Aquamarine seam. A tall blue dorsal fin rises from a cliff ledge with two swept side fins trailing behind. The whole cluster leans like a fish turning; the fin edge, not a crystal point, draws the eye.

## Turnaround view

Front shows the dorsal fin and both swept tips; side shows the 2.2-stud depth and the fins' backward rake; top shows a 4.6-stud span above a narrow 3.0-stud ledge.

## Exploded structural view

Cliff ledge base, dorsal fin, two swept side fins, fin roots, indigo core, sparkle emitter and HP billboard. The side fins are surface wings with no collision.

## Seven-point numerical build

1. **Overview and bounding box.** 4.60 wide x 4.00 high x 2.20 deep studs; 9 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** dorsal fin 48%, side fins 28%, ledge base 18%, glow 6%
3. **Complete parts count.** 9 authored parts. Features: tall dorsal fin, two swept side fins, cliff ledge base, indigo core.
4. **Palette and material.** primary #6CCFFF RGB (108, 207, 255); accent #DAF8FF RGB (218, 248, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one indigo PointLight, 14 studs, brightness 1.0; fin sparkle rate 5
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **4.60 × 4.00 × 2.20 studs**
- Colours: #6CCFFF; #DAF8FF
- Features: tall dorsal fin, two swept side fins, cliff ledge base, indigo core
- Meshable: `true`

## Collision and LOD

- Collision: ledge and dorsal fin collide; the two side fins do not
- LOD: full fin cluster under 90 studs; dorsal fin, ledge and one side fin at distance
- Pivot: ground contact below the dorsal fin root

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
