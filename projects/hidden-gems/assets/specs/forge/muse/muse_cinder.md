# Cinder Muse Spirit

**Family:** `muse`  **Source roster:** `Muses`  **Runtime owner:** `MuseCompanion.luau`  **Role:** Epic gem-spirit companion  **Meshable:** `yes`

## Hero view

Three-quarter local view of the Cinder Muse spirit. A small faceted core floats inside 6 orbit shards; a six-point crown halo is a separate additive assembly. The Epic spirit must never look like a mining vein or a reward object.

## Turnaround view

Core, 6 shards, a six-point crown halo and trail from front, side and top; no shard touches the player.

## Exploded structural view

Core, shard 1-6, a six-point crown halo, inner sparkle and local trail.

## Seven-point numerical build

1. **Overview and bounding box.** 3.30 wide x 3.58 high x 3.30 deep studs; 9 authored parts; source Muses; runtime MuseCompanion.luau.
2. **Proportions.** core 32%, six orbit shards 38%, crown halo 20%, trail 10%
3. **Complete parts count.** 9 authored parts. Features: faceted core, six orbit shards, crown halo, flickering trail.
4. **Palette and material.** primary #FF8A5C RGB (255, 138, 92); accent #FFE2B0 RGB (255, 226, 176); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** one strong core light and six crown tips; cosmetic only
6. **Moving and articulated assemblies.** local 1.35-stud orbit with a 0.16-stud bob; crown tips pulse in sequence
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `spirit`
- Size: **3.30 × 3.58 × 3.30 studs**
- Colours: #FF8A5C; #FFE2B0
- Features: faceted core, six orbit shards, crown halo, flickering trail
- Meshable: `true`

## Collision and LOD

- Collision: none; local-only companion
- LOD: full spirit under 45 studs; core plus halo beyond
- Pivot: core centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
