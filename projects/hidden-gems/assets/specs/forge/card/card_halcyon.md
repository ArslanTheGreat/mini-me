# Halcyon Inspect Card

**Family:** `card`  **Source roster:** `Cards`  **Runtime owner:** `CardDeck.luau`  **Role:** Legendary living-gem card  **Meshable:** `no — composition or UI`

## Hero view

Front-on Halcyon inspect card, tilted 12 degrees in the local ViewportFrame. The Legendary layout uses a layered portrait behind a thin aura ring, with four corner filigree and a crown level plaque. The portrait is the first read; the level surface and rank trim stay legible at 320px card width. This is UI art, not a world mesh.

## Turnaround view

Card front, 12-degree orbit and back. The rarity trim stays inside the local frame in every view.

## Exploded structural view

Frame, portrait layers, inner glow, type band, level surface, rank trim, aura and leader badge.

## Seven-point numerical build

1. **Overview and bounding box.** 2.80 wide x 4.20 high x 0.28 deep studs; 8 authored parts; source Cards; runtime CardDeck.luau.
2. **Proportions.** filigree 17%, layered portrait 64%, crown plaque 12%, aura and stars 7%
3. **Complete parts count.** 8 authored parts. Features: four-corner filigree frame, layered portrait, crown level plaque, four-star rank trim, aura ring.
4. **Palette and material.** primary #FFD66E RGB (255, 214, 110); accent #FFF8CA RGB (255, 248, 202); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** local aura ring and four corner glints; no world light
6. **Moving and articulated assemblies.** local 12-degree orbit while inspected; no world motion
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `card`
- Size: **2.80 × 4.20 × 0.28 studs**
- Colours: #FFD66E; #FFF8CA
- Features: four-corner filigree frame, layered portrait, crown level plaque, four-star rank trim, aura ring
- Meshable: `false`

## Collision and LOD

- Collision: none; UI only
- LOD: one card at all sizes; responsive reflow owns layout
- Pivot: card centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
