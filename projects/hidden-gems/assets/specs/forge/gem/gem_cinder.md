# Cinder

**Family:** `gem`  **Source roster:** `Mining ROSTERS`  **Runtime owner:** `Boot.make_deposit`  **Role:** Epic hot orange seam-runner  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Cinder seam. A single orange flame spire climbs out of a basalt plinth while three shorter tongues lean up its left side. The charred crown tips forward, so the silhouette reads as fire caught in stone, not a generic spike.

## Turnaround view

Front shows the asymmetric three-tongue step; side shows the crown overhang and the 6-degree forward lean; top shows a 3.0-stud triangular base with the vent open on the approach side.

## Exploded structural view

Basalt plinth, flame spire, three rising tongues, charred crown, ember vent, core, sparkle emitter and HP billboard. The vent is a surface recess, not a second light.

## Seven-point numerical build

1. **Overview and bounding box.** 3.00 wide x 5.60 high x 3.00 deep studs; 11 authored parts; source Mining ROSTERS; runtime Boot.make_deposit.
2. **Proportions.** flame spire 42%, rising tongues 26%, crown 14%, plinth 12%, glow 6%
3. **Complete parts count.** 11 authored parts. Features: flame spire, three rising tongues, charred crown, ember vent, basalt plinth.
4. **Palette and material.** primary #FF8A5C RGB (255, 138, 92); accent #FFE2B0 RGB (255, 226, 176); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one orange PointLight, 15 studs, brightness 1.4; ember sparkle rate 9
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **3.00 × 5.60 × 3.00 studs**
- Colours: #FF8A5C; #FFE2B0
- Features: flame spire, three rising tongues, charred crown, ember vent, basalt plinth
- Meshable: `true`

## Collision and LOD

- Collision: plinth and flame spire collide; tongues and crown are non-colliding
- LOD: full flame cluster under 90 studs; spire, crown and plinth at distance
- Pivot: ground contact below the flame spire

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
