# Ruin Elevator

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** vertical ruins-to-trench transit  **Meshable:** `yes`

## Hero view

Low three-quarter view of the Ruin Elevator. A narrow stone tower rises 58 studs with two exposed counterweight rails and a small cage platform at the base. The signal lantern is the only warm point; the tower must read vertically from the ruin floor.

## Turnaround view

Front shows the cage opening and both rails; side shows the 24-stud square tower and the anchor arms; top shows the cage platform centred inside a 24-stud footprint with the lantern offset on the approach corner.

## Exploded structural view

Stone tower, two counterweight rails, cage platform, cage gate, two anchor arms, signal lantern, lift call plate, roof cap and cable drum. The lift travel is a server state.

## Seven-point numerical build

1. **Overview and bounding box.** 24.00 wide x 58.00 high x 24.00 deep studs; 15 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** stone tower 50%, counterweight rails 18%, cage platform 14%, anchor arms 10%, lantern 8%
3. **Complete parts count.** 15 authored parts. Features: stone tower, counterweight rails, cage platform, two anchor arms, signal lantern.
4. **Palette and material.** primary #3E3A34 RGB (62, 58, 52); accent #D69A70 RGB (214, 154, 112); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one warm signal lantern at 10 studs; no moving light on the cage
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **24.00 × 58.00 × 24.00 studs**
- Colours: #3E3A34; #D69A70
- Features: stone tower, counterweight rails, cage platform, two anchor arms, signal lantern
- Meshable: `true`

## Collision and LOD

- Collision: tower, rails and cage platform collide; lantern and anchor arms do not
- LOD: full tower under 150 studs; tower, cage and lantern at distance
- Pivot: ground contact at the tower base centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
