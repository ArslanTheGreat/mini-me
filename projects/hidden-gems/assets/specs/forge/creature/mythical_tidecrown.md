# The Tidecrown

**Family:** `creature`  **Source roster:** `Mythicals`  **Runtime owner:** `LivingWorld.luau`  **Role:** Glasswater Deeps mythical serpent  **Meshable:** `yes`

## Hero view

Wide three-quarter sighting of The Tidecrown. The serpent silhouette is readable against its biome at the authored sight radius; the crown and trail are the second read. This is a rare world creature, not a reward node.

## Turnaround view

Front, side and top of the The Tidecrown; the crown, wing/fin span and tail stay inside the authored orbit.

## Exploded structural view

Body, head, crown, eyes, limbs or nine segments, tail, trail and sight marker.

## Seven-point numerical build

1. **Overview and bounding box.** 36.80 wide x 8.05 high x 23.00 deep studs; 30 authored parts; source Mythicals; runtime LivingWorld.luau.
2. **Proportions.** body 44%, head/crown 20%, limbs or segments 26%, trail and aura 10%
3. **Complete parts count.** 30 authored parts. Features: serpent, mythical crown, trail, sighting aura.
4. **Palette and material.** primary #268AAE RGB (38, 138, 174); accent #74FFEE RGB (116, 255, 238); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon crown and trail; 20-stud local light
6. **Moving and articulated assemblies.** deterministic orbit, bob and bank as authored in Mythicals
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **36.80 × 8.05 × 23.00 studs**
- Colours: #268AAE; #74FFEE
- Features: serpent, mythical crown, trail, sighting aura
- Meshable: `true`

## Collision and LOD

- Collision: none; rare cosmetic creature
- LOD: full silhouette under 120 studs; body and crown beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
