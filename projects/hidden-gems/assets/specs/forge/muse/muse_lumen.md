# Lumen Muse Spirit

**Family:** `muse`  **Source roster:** `Muses`  **Runtime owner:** `MuseCompanion.luau`  **Role:** Common gem-spirit companion  **Meshable:** `yes`

## Hero view

Three-quarter local view of the Lumen Muse spirit. A small faceted core floats inside 4 orbit shards; a soft unbroken ring is a separate additive assembly. The Common spirit must never look like a mining vein or a reward object.

## Turnaround view

Core, 4 shards, a soft unbroken ring and trail from front, side and top; no shard touches the player.

## Exploded structural view

Core, shard 1-4, a soft unbroken ring, inner sparkle and local trail.

## Seven-point numerical build

1. **Overview and bounding box.** 3.20 wide x 3.52 high x 3.20 deep studs; 7 authored parts; source Muses; runtime MuseCompanion.luau.
2. **Proportions.** core 38%, four orbit shards 32%, soft halo 20%, trail 10%
3. **Complete parts count.** 7 authored parts. Features: faceted core, four calm orbit shards, soft ring halo, short trail.
4. **Palette and material.** primary #96ECD6 RGB (150, 236, 214); accent #E8FFF8 RGB (232, 255, 248); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one low local core light; soft ring halo, cosmetic only
6. **Moving and articulated assemblies.** local 1.1-stud orbit with a 0.10-stud bob; pauses at rank thresholds
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `spirit`
- Size: **3.20 × 3.52 × 3.20 studs**
- Colours: #96ECD6; #E8FFF8
- Features: faceted core, four calm orbit shards, soft ring halo, short trail
- Meshable: `true`

## Collision and LOD

- Collision: none; local-only companion
- LOD: full spirit under 45 studs; core plus halo beyond
- Pivot: core centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
