# Reef Air-Dome

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** oxygen refill and safe stop  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Reef Air-Dome. A pale geodesic dome sits inside a dark reef scaffold, with two airlock collars on the approach side and one cyan roof beacon. The curved shell must read instantly as a safe air pocket, not a solid rock.

## Turnaround view

Front shows the two airlock collars and the dome arc; side repeats the arc with the scaffold legs; top shows a 46-stud circular dome, two collars and one offset beacon inside the rim.

## Exploded structural view

Scaffold legs, lower ring, dome shell, two airlock collars, oxygen terminal, roof beacon, interior light, sign and ladder. The interior is a real air space with no collision fill.

## Seven-point numerical build

1. **Overview and bounding box.** 46.00 wide x 30.00 high x 46.00 deep studs; 18 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** dome shell 48%, airlock collars 18%, reef scaffold 16%, terminal 10%, beacon 8%
3. **Complete parts count.** 18 authored parts. Features: geodesic air-dome, two airlock collars, oxygen terminal, reef scaffold, roof beacon.
4. **Palette and material.** primary #C6D4DC RGB (198, 212, 220); accent #74EEE0 RGB (116, 238, 224); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one cyan roof beacon and a warm terminal lamp; interior light stays inside the dome
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **46.00 × 30.00 × 46.00 studs**
- Colours: #C6D4DC; #74EEE0
- Features: geodesic air-dome, two airlock collars, oxygen terminal, reef scaffold, roof beacon
- Meshable: `true`

## Collision and LOD

- Collision: scaffold, floor ring, dome shell and collars collide; beacon and sign do not
- LOD: full dome under 130 studs; shell, collars and beacon at distance
- Pivot: ground contact at the dome floor-ring centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
