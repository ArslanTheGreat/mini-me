# Nix the Trench Scout

**Family:** `character`  **Source roster:** `Abyss NPCS`  **Runtime owner:** `RegionNPCs.luau`  **Role:** Trench scout  **Meshable:** `yes`

## Hero view

Three-quarter front of Nix the Trench Scout, Trench scout. The slim black drysuit and blue visor is the archetype read; the head and chest accent carry the look-at animation. The model stands on the authored shelf and is never a floating block.

## Turnaround view

Front, side and top of the pressure rig; the helmet and prop stay inside a 5.4-stud silhouette.

## Exploded structural view

Root, torso, head, helmet, arms, legs, prop, role light, speech bubble and comms cue.

## Seven-point numerical build

1. **Overview and bounding box.** 4.60 wide x 7.00 high x 3.00 deep studs; 12 authored parts; source Abyss NPCS; runtime RegionNPCs.luau.
2. **Proportions.** torso 34%, head 16%, limbs 25%, suit and props 25%
3. **Complete parts count.** 12 authored parts. Features: slim black drysuit and blue visor, head look-at, speech bubble, comms cue.
4. **Palette and material.** primary #141C26 RGB (20, 28, 38); accent #5880FF RGB (88, 128, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent role light and sonar cue; no reward light
6. **Moving and articulated assemblies.** server idle, head look-at, leg motion and small patrol
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `character`
- Size: **4.60 × 7.00 × 3.00 studs**
- Colours: #141C26; #5880FF
- Features: slim black drysuit and blue visor, head look-at, speech bubble, comms cue
- Meshable: `true`

## Collision and LOD

- Collision: non-collidable NPC parts; anchored root and shelf
- LOD: full body under 70 studs; helmet and accent beyond
- Pivot: shelf ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
