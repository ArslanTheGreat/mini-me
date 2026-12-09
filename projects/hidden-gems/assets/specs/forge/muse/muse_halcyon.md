# Halcyon Muse Spirit

**Family:** `muse`  **Source roster:** `Muses`  **Runtime owner:** `MuseCompanion.luau`  **Role:** Legendary gem-spirit companion  **Meshable:** `yes`

## Hero view

Three-quarter local view of the Halcyon Muse spirit. A small faceted core floats inside 8 orbit shards; a full eight-segment wreath is a separate additive assembly. The Legendary spirit must never look like a mining vein or a reward object.

## Turnaround view

Core, 8 shards, a full eight-segment wreath and trail from front, side and top; no shard touches the player.

## Exploded structural view

Core, shard 1-8, a full eight-segment wreath, inner sparkle and local trail.

## Seven-point numerical build

1. **Overview and bounding box.** 3.40 wide x 3.64 high x 3.40 deep studs; 11 authored parts; source Muses; runtime MuseCompanion.luau.
2. **Proportions.** core 28%, eight orbit shards 40%, wreath halo 22%, ribbon trail 10%
3. **Complete parts count.** 11 authored parts. Features: faceted core, eight orbit shards, full wreath halo, long ribbon trail.
4. **Palette and material.** primary #FFD66E RGB (255, 214, 110); accent #FFF8CA RGB (255, 248, 202); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one strong core light and a complete wreath ring; cosmetic only
6. **Moving and articulated assemblies.** local 1.5-stud orbit with a 0.18-stud bob; the wreath opens as the spirit turns
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `spirit`
- Size: **3.40 × 3.64 × 3.40 studs**
- Colours: #FFD66E; #FFF8CA
- Features: faceted core, eight orbit shards, full wreath halo, long ribbon trail
- Meshable: `true`

## Collision and LOD

- Collision: none; local-only companion
- LOD: full spirit under 45 studs; core plus halo beyond
- Pivot: core centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
