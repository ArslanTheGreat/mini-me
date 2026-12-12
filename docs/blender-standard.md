# The standard we now build to

This is Master's brief, written down so every later asset starts from it. It applies to
everything under `projects/hidden-gems/assets/original/` and to every builder in
`scripts/blender/`.

## Before modelling

1. **State the triangle budget first.** Every asset opens with a number in its builder:
   a pickaxe under 8,000 triangles, the tideferry under 20,000, the forge under 30,000,
   each LOD half of that and then a quarter of that. A budget written after the mesh is a
   description, not a budget.
2. **Blockout first.** Build the silhouette from primitives, look at it from 10 m, fix the
   proportions, and only then add plates, rivets and wear. A beautiful detail on the wrong
   silhouette is waste.

## While modelling

3. **Edge loops where it bends.** One extra ring at a bend; nothing bends as a single crease.
4. **Real thickness on anything sharp.** A plate gets `SOLIDIFY` or a real extrusion. No
   zero-thickness shells: they read as paper and they break the bevel.
5. **A beveled edge on every hard corner.** 1 to 2 cm on a pickaxe, 3 cm on the forge, then a
   Weighted Normal modifier so the flat faces stay flat.
6. **UVs inside 0-1, no overlaps, 16 px padding at 1024.** Smart UV Project for plates, box or
   cylinder projection for a barrel, a post or a rope.
7. **Opaque textures only.** No alpha on a Roblox surface asset: the engine sorts transparent
   surfaces badly and the whole prop has to draw twice.

## Baking and LODs

8. **Bake normal and AO high-to-low.** The high-poly pass carries the detail; the low mesh
   carries the maps. Base colour, roughness and normal go out at 1024, at 2048 for a hero
   asset, and they are packed into the GLB.
9. **LODs at about 50% and 25%**, each decimated from the full mesh, never from the previous
   LOD. Weighted normals after the decimate, so the bevel still reads.

## Export

10. **Transforms applied, origin at ground level.** One mesh per asset, one GLB, textures
    packed, tangents on, vertex colours on, Y-up for Roblox.
11. **Nothing uploaded and nothing published without the operator.** The upload script needs
    the Open Cloud key; this pipeline stops at the GLB.

## Review, every stage

12. **Render front, side, back, three-quarter and one close-up** after the blockout, after the
    detail, after the bake and after the LODs.
13. **Name the three weakest things, fix them, look again.** Write the three in the capture
    notes even when they are small.
14. **Judge the silhouette from 10 m and the detail at arm's length.** If it does not read at
    10 m the player will never see the rivets; if it falls apart at arm's length the close-up
    render will show it.
