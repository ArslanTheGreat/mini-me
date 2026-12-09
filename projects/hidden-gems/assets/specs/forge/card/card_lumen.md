# Lumen Inspect Card

**Family:** `card`  **Source roster:** `Cards`  **Runtime owner:** `CardDeck.luau`  **Role:** Common living-gem card  **Meshable:** `no — composition or UI`

## Hero view

Front-on Lumen inspect card, tilted 12 degrees in the local ViewportFrame. The Common layout uses a centred bust in a plain inner field, with one corner notch and one level tab. The portrait is the first read; the level surface and rank trim stay legible at 320px card width. This is UI art, not a world mesh.

## Turnaround view

Card front, 12-degree orbit and back. The rarity trim stays inside the local frame in every view.

## Exploded structural view

Frame, portrait layers, inner glow, type band, level surface, rank trim, aura and leader badge.

## Seven-point numerical build

1. **Overview and bounding box.** 2.80 wide x 4.20 high x 0.28 deep studs; 5 authored parts; source Cards; runtime CardDeck.luau.
2. **Proportions.** frame 20%, centred portrait 66%, level tab 9%, rank trim 5%
3. **Complete parts count.** 5 authored parts. Features: plain rarity frame, centred bust portrait, single level tab, calm rank trim.
4. **Palette and material.** primary #96ECD6 RGB (150, 236, 214); accent #E8FFF8 RGB (232, 255, 248); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** soft local rim only; no animated aura
6. **Moving and articulated assemblies.** local 12-degree orbit while inspected; no world motion
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `card`
- Size: **2.80 × 4.20 × 0.28 studs**
- Colours: #96ECD6; #E8FFF8
- Features: plain rarity frame, centred bust portrait, single level tab, calm rank trim
- Meshable: `false`

## Collision and LOD

- Collision: none; UI only
- LOD: one card at all sizes; responsive reflow owns layout
- Pivot: card centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
