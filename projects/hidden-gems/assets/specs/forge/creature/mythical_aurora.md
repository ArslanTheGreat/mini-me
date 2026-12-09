# Aurora, the Frost Stag

**Family:** `creature`  **Source roster:** `Mythicals`  **Runtime owner:** `LivingWorld.luau`  **Role:** Frost Ridge mythical stag  **Meshable:** `yes`

## Hero view

Wide three-quarter sighting of Aurora, the Frost Stag. The stag silhouette is readable against its biome at the authored sight radius; the crown and trail are the second read. This is a rare world creature, not a reward node.

## Turnaround view

Front, side and top of the Aurora, the Frost Stag; the crown, wing/fin span and tail stay inside the authored orbit.

## Exploded structural view

Body, head, crown, eyes, limbs or nine segments, tail, trail and sight marker.

## Seven-point numerical build

1. **Overview and bounding box.** 25.20 wide x 4.95 high x 9.00 deep studs; 25 authored parts; source Mythicals; runtime LivingWorld.luau.
2. **Proportions.** body 44%, head/crown 20%, limbs or segments 26%, trail and aura 10%
3. **Complete parts count.** 25 authored parts. Features: stag, mythical crown, trail, sighting aura.
4. **Palette and material.** primary #58A4E0 RGB (88, 164, 224); accent #AEF4FF RGB (174, 244, 255); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** accent Neon crown and trail; 20-stud local light
6. **Moving and articulated assemblies.** deterministic orbit, bob and bank as authored in Mythicals
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `creature`
- Size: **25.20 × 4.95 × 9.00 studs**
- Colours: #58A4E0; #AEF4FF
- Features: stag, mythical crown, trail, sighting aura
- Meshable: `true`

## Collision and LOD

- Collision: none; rare cosmetic creature
- LOD: full silhouette under 120 studs; body and crown beyond
- Pivot: body centre

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
