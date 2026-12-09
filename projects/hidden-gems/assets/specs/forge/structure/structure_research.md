# Tidewreck Research Station

**Family:** `structure`  **Source roster:** `Abyss STRUCTURES`  **Runtime owner:** `AbyssWorld.luau`  **Role:** marine codex and lore  **Meshable:** `yes`

## Hero view

Three-quarter front-left of the Tidewreck Research Station. A long slate lab hull rests in a mooring clamp, a wide blue observation window faces the reef and a thin antenna mast rises off the stern. The window and mast make it read as a working station, not a bunker.

## Turnaround view

Front shows the 38-stud lab width and full observation window; side shows the 52-stud hull and stern mast; top shows the clamp at the bow, console hatch and antenna footprint.

## Exploded structural view

Mooring clamp, lab hull, observation window, archive console, antenna mast, roof vent, entry hatch, rail, cable runs and station lamp.

## Seven-point numerical build

1. **Overview and bounding box.** 38.00 wide x 24.00 high x 52.00 deep studs; 20 authored parts; source Abyss STRUCTURES; runtime AbyssWorld.luau.
2. **Proportions.** lab hull 44%, observation window 16%, archive console 14%, antenna mast 14%, mooring clamp 12%
3. **Complete parts count.** 20 authored parts. Features: long lab hull, observation window, archive console, antenna mast, mooring clamp.
4. **Palette and material.** primary #364252 RGB (54, 66, 82); accent #7EBEFF RGB (126, 190, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one cool observation-window glow and a red antenna tip; archive screen is local
6. **Moving and articulated assemblies.** static landmark; doors, lifts and cranes are server-owned states
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `structure`
- Size: **38.00 × 24.00 × 52.00 studs**
- Colours: #364252; #7EBEFF
- Features: long lab hull, observation window, archive console, antenna mast, mooring clamp
- Meshable: `true`

## Collision and LOD

- Collision: mooring clamp, lab hull and observation frame collide; antenna and rails do not
- LOD: full station under 130 studs; hull, window and mast at distance
- Pivot: ground contact at the mooring clamp

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
