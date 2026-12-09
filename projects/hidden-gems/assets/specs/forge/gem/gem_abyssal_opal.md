# Abyssal Opal

**Family:** `gem`  **Source roster:** `Abyss ZONES`  **Runtime owner:** `AbyssWorld.build_seam`  **Role:** vent-cathedral opal  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Abyssal Opal seam. Seven opal blades open from a dark vent mouth like a deep-sea fan, joined by a thin pearly membrane. The fan is wider than tall and must keep its vent mouth visible below.

## Turnaround view

Front shows all seven blades at graded heights; side shows the 2.4-stud membrane bow; top shows a 104-degree fan over a 5.2-stud vent mouth, with every tip inside the 6.0-stud span.

## Exploded structural view

Vent-mouth base, seven opal fan blades, membrane, hinge collar, abyssal core, sparkle emitters and HP billboard. The membrane is non-colliding and the vent stays open.

## Seven-point numerical build

1. **Overview and bounding box.** 5.20 wide x 4.60 high x 2.40 deep studs; 14 authored parts; source Abyss ZONES; runtime AbyssWorld.build_seam.
2. **Proportions.** fan blades 46%, vent base 26%, membrane 18%, glow 10%
3. **Complete parts count.** 14 authored parts. Features: seven opal fan blades, vent-mouth base, opal membrane, abyssal core.
4. **Palette and material.** primary #FF9ADA RGB (255, 154, 218); accent #FFE2F4 RGB (255, 226, 244); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one opal PointLight, 16 studs, brightness 1.2; seven 9-rate sparkles
6. **Moving and articulated assemblies.** static cluster; local light pulse only, never a moving collision body
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `crystal`
- Size: **5.20 × 4.60 × 2.40 studs**
- Colours: #FF9ADA; #FFE2F4
- Features: seven opal fan blades, vent-mouth base, opal membrane, abyssal core
- Meshable: `true`

## Collision and LOD

- Collision: vent base and centre blade collide; the six outer blades and membrane do not
- LOD: full fan under 110 studs; centre blade, vent base and membrane at distance
- Pivot: ground contact at the vent-mouth centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
