# Vesper Inspect Card

**Family:** `card`  **Source roster:** `Cards`  **Runtime owner:** `CardDeck.luau`  **Role:** Rare living-gem card  **Meshable:** `no — composition or UI`

## Hero view

Front-on Vesper inspect card, tilted 12 degrees in the local ViewportFrame. The Rare layout uses a split portrait with the gem half turned away, two small level tabs and double trim. The portrait is the first read; the level surface and rank trim stay legible at 320px card width. This is UI art, not a world mesh.

## Turnaround view

Card front, 12-degree orbit and back. The rarity trim stays inside the local frame in every view.

## Exploded structural view

Frame, portrait layers, inner glow, type band, level surface, rank trim, aura and leader badge.

## Seven-point numerical build

1. **Overview and bounding box.** 2.80 wide x 4.20 high x 0.28 deep studs; 6 authored parts; source Cards; runtime CardDeck.luau.
2. **Proportions.** frame 19%, split portrait 67%, twin tabs 8%, rank trim 6%
3. **Complete parts count.** 6 authored parts. Features: split rarity frame, split portrait panel, twin level tabs, double rank trim.
4. **Palette and material.** primary #A684FF RGB (166, 132, 255); accent #E0D6FF RGB (224, 214, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** two local rim accents at the split; no world light
6. **Moving and articulated assemblies.** local 12-degree orbit while inspected; no world motion
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `card`
- Size: **2.80 × 4.20 × 0.28 studs**
- Colours: #A684FF; #E0D6FF
- Features: split rarity frame, split portrait panel, twin level tabs, double rank trim
- Meshable: `false`

## Collision and LOD

- Collision: none; UI only
- LOD: one card at all sizes; responsive reflow owns layout
- Pivot: card centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
