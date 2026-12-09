# Candela Lantern

**Family:** `tool`  **Source roster:** `ToolCatalog`  **Runtime owner:** `ToolFactory.luau`  **Role:** Lantern utility tool  **Meshable:** `yes`

## Hero view

Three-quarter front-right of the Candela Lantern. The glass mantle is the read, the grip stays clear of the character's hand and the warm light carries the accent. It is a tool silhouette, not a second pickaxe.

## Turnaround view

Front, side and top of the tool; the working end stays inside the 3.2-stud length and 1.6-stud width.

## Exploded structural view

Grip, body, working head or dish, accent core, latch and effect node.

## Seven-point numerical build

1. **Overview and bounding box.** 1.60 wide x 3.20 high x 0.80 deep studs; 9 authored parts; source ToolCatalog; runtime ToolFactory.luau.
2. **Proportions.** handle 58%, working head 32%, collar/core 8%, wrap 2%
3. **Complete parts count.** 9 authored parts. Features: glass mantle, brass cage, warm light.
4. **Palette and material.** primary #5C4630 RGB (92, 70, 48); accent #FFD696 RGB (255, 214, 150); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent core or scanner ring only; server owns range and cooldown
6. **Moving and articulated assemblies.** local grip and swing; no moving collision part
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `tool`
- Size: **1.60 × 3.20 × 0.80 studs**
- Colours: #5C4630; #FFD696
- Features: glass mantle, brass cage, warm light
- Meshable: `true`

## Collision and LOD

- Collision: none; Tool handle is non-colliding
- LOD: one tool silhouette at all distances
- Pivot: grip centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
