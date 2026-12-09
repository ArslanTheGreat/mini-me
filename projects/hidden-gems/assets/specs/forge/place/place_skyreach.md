# Skyreach

**Family:** `place`  **Source roster:** `ArchipelagoLayout SKY`  **Runtime owner:** `Archipelago.luau`  **Role:** floating sky island at Y 330  **Meshable:** `no — composition or UI`

## Hero view

Harbor eye-level hero looking up: the Skyreach underside is a distinct floating silhouette, the observatory dome catches the gold high tor and the waterfall falls 340 studs without hitting the meadow.

## Turnaround view

Four aerial quadrants plus a top view; the sky dock, high tor and waterfall stay inside the 430-stud radius.

## Exploded structural view

Floating shell, grass cap, observatory, high tor, pool, waterfall, shards, clouds and dock.

## Seven-point numerical build

1. **Overview and bounding box.** 860.00 wide x 130.00 high x 860.00 deep studs; 1 authored parts; source ArchipelagoLayout SKY; runtime Archipelago.luau.
2. **Proportions.** floating shell 50%, grass and landmark 30%, waterfall 12%, clouds 8%
3. **Complete parts count.** 1 authored parts. Features: floating shell, observatory, gold high tor, waterfall, sky dock.
4. **Palette and material.** primary #76C47E RGB (118, 196, 126); accent #FFD678 RGB (255, 214, 120); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** gold high-tor light and cyan pool; no global Lighting ownership
6. **Moving and articulated assemblies.** static island; clouds and waterfall are authored local motion
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `composition`
- Size: **860.00 × 130.00 × 860.00 studs**
- Colours: #76C47E; #FFD678
- Features: floating shell, observatory, gold high tor, waterfall, sky dock
- Meshable: `false`

## Collision and LOD

- Collision: grass and building floors collide; clouds and waterfall do not
- LOD: composition; prop-level LOD is owned by the prop sheet
- Pivot: island centre at Y 330

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
