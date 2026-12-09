# Titanium Pickaxe

**Family:** `tool`  **Source roster:** `ToolCatalog PICKAXE_TIERS`  **Runtime owner:** `Pickaxe.luau`  **Role:** Pickaxe tier — swept precision head  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Titanium Pickaxe. The swept precision head is readable from the first-person and third-person grip; the core sits above the fist and the blade face points +Z. The Hero silhouette is absolute.

## Turnaround view

Orthographic front, side and top inside 2.10 x 3.90 x 0.95 studs.

## Exploded structural view

Handle, grip bands, collar, blade, counterweight, core and VFX socket.

## Seven-point numerical build

1. **Overview and bounding box.** 2.10 wide x 3.90 high x 0.95 deep studs; 9 authored parts; source ToolCatalog PICKAXE_TIERS; runtime Pickaxe.luau.
2. **Proportions.** handle 58%, head 32%, collar/core 8%, wrap 2%
3. **Complete parts count.** 9 authored parts. Features: handle, swept precision head, collar core, counterweight.
4. **Palette and material.** primary #C8D8E4 RGB (200, 216, 228); accent #50E2F5 RGB (80, 226, 245); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** core PointLight 4 + level x 0.35; one sparkle emitter
6. **Moving and articulated assemblies.** client swing and trail; server owns damage and cooldown
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `tool`
- Size: **2.10 × 3.90 × 0.95 studs**
- Colours: #C8D8E4; #50E2F5
- Features: handle, swept precision head, collar core, counterweight
- Meshable: `true`

## Collision and LOD

- Collision: none; Tool handle non-colliding
- LOD: one mesh at all distances; fallback only on load failure
- Pivot: grip centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
