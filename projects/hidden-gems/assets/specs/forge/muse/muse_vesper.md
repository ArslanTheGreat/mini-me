# Vesper Muse Spirit

**Family:** `muse`  **Source roster:** `Muses`  **Runtime owner:** `MuseCompanion.luau`  **Role:** Rare gem-spirit companion  **Meshable:** `yes`

## Hero view

Three-quarter local view of the Vesper Muse spirit. A small faceted core floats inside 5 orbit shards; two offset rings is a separate additive assembly. The Rare spirit must never look like a mining vein or a reward object.

## Turnaround view

Core, 5 shards, two offset rings and trail from front, side and top; no shard touches the player.

## Exploded structural view

Core, shard 1-5, two offset rings, inner sparkle and local trail.

## Seven-point numerical build

1. **Overview and bounding box.** 3.25 wide x 3.55 high x 3.25 deep studs; 8 authored parts; source Muses; runtime MuseCompanion.luau.
2. **Proportions.** core 34%, five orbit shards 36%, twin halo 20%, trail 10%
3. **Complete parts count.** 8 authored parts. Features: faceted core, five orbit shards, twin ring halo, split trail.
4. **Palette and material.** primary #A684FF RGB (166, 132, 255); accent #E0D6FF RGB (224, 214, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one core light and two thin halo rings; cosmetic only
6. **Moving and articulated assemblies.** local 1.2-stud orbit with a 0.12-stud bob; the two rings counter-rotate
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `spirit`
- Size: **3.25 × 3.55 × 3.25 studs**
- Colours: #A684FF; #E0D6FF
- Features: faceted core, five orbit shards, twin ring halo, split trail
- Meshable: `true`

## Collision and LOD

- Collision: none; local-only companion
- LOD: full spirit under 45 studs; core plus halo beyond
- Pivot: core centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
