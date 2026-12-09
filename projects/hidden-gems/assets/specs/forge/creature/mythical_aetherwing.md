# The Aetherwing

**Family:** `creature`  **Source roster:** `Mythicals`  **Runtime owner:** `LivingWorld.luau`  **Role:** Skyreach mythical skywhale  **Meshable:** `yes`

## Hero view

Wide three-quarter sighting of The Aetherwing. The skywhale silhouette is readable against its biome at the authored sight radius; the crown and trail are the second read. This is a rare world creature, not a reward node.

## Turnaround view

Front, side and top of the The Aetherwing; the crown, wing/fin span and tail stay inside the authored orbit.

## Exploded structural view

Body, head, crown, eyes, limbs or nine segments, tail, trail and sight marker.

## Seven-point numerical build

1. **Overview and bounding box.** 35.20 wide x 12.10 high x 22.00 deep studs; 21 authored parts; source Mythicals; runtime LivingWorld.luau.
2. **Proportions.** body 44%, head/crown 20%, limbs or segments 26%, trail and aura 10%
3. **Complete parts count.** 21 authored parts. Features: skywhale, mythical crown, trail, sighting aura.
4. **Palette and material.** primary #E0BA76 RGB (224, 186, 118); accent #FFF4C6 RGB (255, 244, 198); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon crown and trail; 20-stud local light
6. **Moving and articulated assemblies.** deterministic orbit, bob and bank as authored in Mythicals
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **35.20 × 12.10 × 22.00 studs**
- Colours: #E0BA76; #FFF4C6
- Features: skywhale, mythical crown, trail, sighting aura
- Meshable: `true`

## Collision and LOD

- Collision: none; rare cosmetic creature
- LOD: full silhouette under 120 studs; body and crown beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
