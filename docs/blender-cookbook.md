# The Blender cookbook

Every page below is a runnable file in `scripts/blender/cookbook/`. Each one builds the
same mesh of about 10,000 faces twice: once by the route we now use, and once by the
route we avoid, and reports both times. The numbers are from the run that wrote this
file, on the build machine, with Blender 4.5 LTS in background mode.

Run them all:

```bash
bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
  --python scripts/blender/cookbook/run_all.py
```

| technique | triangles | fast route | slow route | slow / fast |
|---|---|---|---|---|
| BMesh loops instead of operators | 10,804 | 0.002 s | 0.020 s | 11.1x |
| Bevel with weighted normals | 10,804 | 0.006 s | 0.066 s | 11.0x |
| Inset a face | 10,804 | 0.005 s | 0.018 s | 3.8x |
| Loop cut | 10,804 | 0.003 s | 5.670 s | 1793.9x |
| Extrude along normals | 10,804 | 0.008 s | 0.136 s | 17.7x |
| Bridge edge loops | 10,804 | 0.009 s | 0.435 s | 46.0x |
| Boolean plus cleanup | 10,804 | 0.081 s | 0.234 s | 2.9x |
| Solidify | 10,804 | 0.064 s | 0.194 s | 3.0x |
| Shrinkwrap | 10,804 | 0.008 s | 0.035 s | 4.5x |
| Simple Deform | 10,804 | 0.003 s | 0.007 s | 2.3x |
| Array | 10,804 | 0.001 s | 0.025 s | 22.7x |
| Mirror | 10,804 | 0.006 s | 0.028 s | 4.5x |
| Displacement from a texture | 10,804 | 0.005 s | 0.014 s | 2.9x |
| Geometry Nodes scatter | 10,804 | 0.012 s | 0.044 s | 3.6x |
| Curve-based ropes | 10,804 | 0.002 s | 0.015 s | 7.2x |
| Lathe a post | 10,804 | 0.057 s | 0.004 s | 0.1x |
| Loft a blade | 10,804 | 0.003 s | 0.003 s | 0.9x |
| Decimate for LODs | 10,804 | 0.081 s | 0.058 s | 0.7x |
| UV unwrap modes | 10,804 | 0.018 s | 0.494 s | 27.8x |
| Vertex colours for Roblox | 10,804 | 0.045 s | 0.017 s | 0.4x |
| Multi-material join | 10,804 | 0.005 s | 0.039 s | 7.1x |
| Roblox export settings | 10,804 | 0.127 s | 0.024 s | 0.2x |

## BMesh loops instead of operators

`scripts/blender/cookbook/01_bmesh_loops.py`

BMesh loops instead of operators.

What it is for: every repeated edit on a mesh — move a vertex, add a face, set a material,
check an angle. This is the base technique the other 21 pages stand on.
Fast way: `bm = bmesh.new()`, edit the data directly in a Python loop, `bm.to_mesh(mesh)`
once at the end. One conversion, no depsgraph rebuild.
Slow way to avoid: `bpy.ops.object.mode_set(EDIT)` per element, or `bpy.ops.mesh.*` inside a
loop. Every call rebuilds the depsgraph and pushes undo, and the mesh is copied each way.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.002 s, slow 0.020 s..


## Bevel with weighted normals

`scripts/blender/cookbook/02_bevel_weighted.py`

Bevel with weighted normals.

What it is for: a sharp edge catches no light. A 1-2 cm bevel on every hard corner is what
makes iron look forged and stops the razor-thin highlight that reads as a toy.
Fast way: one `bmesh.ops.bevel` over the edges whose face angle is over 30 degrees, then one
Weighted Normal modifier at the end. Two calls for the whole mesh.
Slow way to avoid: a Bevel modifier per object, then a Shade Smooth plus an Edge Split on
each, applied one at a time — the modifier stack is rebuilt per object and the weld seams
double the vertex count.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.006 s, slow 0.066 s..


## Inset a face (and the individual inset)

`scripts/blender/cookbook/03_inset.py`

Inset a face (and the individual inset).

What it is for: a panel, a plate, a rivet bed or a carved band all start with an inset face.
An inset keeps the outer silhouette and makes an inner face that can be pushed in or raised.
Fast way: `bmesh.ops.inset_region` (or `inset_individual`) on the chosen faces in one call.
Slow way to avoid: `bpy.ops.mesh.inset` in Edit mode once per face, which also needs a
selection rebuild and a mode toggle for every plate.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.018 s..


## Loop cut (edges bisected where the mesh bends)

`scripts/blender/cookbook/04_loop_cut.py`

Loop cut (edges bisected where the mesh bends).

What it is for: one extra ring of geometry where a shape bends or a grip wraps, so the bend
is not a single crease. This is the "edge loops where it bends" rule.
Fast way: `bmesh.ops.bisect_plane` on the chosen ring, or `bmesh.ops.subdivide_edges` with a
cut count — one call for every ring at once.
Slow way to avoid: `bpy.ops.mesh.loopcut_slide` per ring, which needs a mouse context in the
3D view and a mode toggle; in background mode it also fails without an area override.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 5.670 s..


## Extrude along normals (thickness on a panel)

`scripts/blender/cookbook/05_extrude_normals.py`

Extrude along normals (thickness on a panel).

What it is for: giving a flat plate real thickness, and pushing a raised band, lip or plate
off a surface. The rule is "real thickness on anything sharp", so every plate gets one.
Fast way: `bmesh.ops.extrude_face_region` then move the new verts along their own normal, in
one pass.
Slow way to avoid: `bpy.ops.mesh.extrude_region_move` with a translate, once per plate, in
Edit mode.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.008 s, slow 0.136 s..


## Bridge two edge loops

`scripts/blender/cookbook/06_bridge_loops.py`

Bridge two edge loops.

What it is for: joining a handle to a head, a pipe to a socket, or two tube sections without a
seam. It is the cheap way to keep one watertight mesh where a boolean would leave a crack.
Fast way: `bmesh.ops.bridge_loops` with both loops' edges — it works out the pairing itself.
Slow way to avoid: adding faces by hand with `bm.faces.new` in the wrong order, or booleaning
two tubes and then deleting the internal cap by hand.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.009 s, slow 0.435 s..


## Boolean, then clean up

`scripts/blender/cookbook/07_boolean_cleanup.py`

Boolean, then clean up.

What it is for: cutting a slot, a socket hole or an eye into a solid. A boolean is the fastest
way to get the cut, and the slowest thing to leave dirty: it makes ngons, stray verts and
caps that catch light.
Fast way: one `BOOLEAN` modifier with the exact solver, applied once, then one `remove_doubles`
and one `dissolve_degenerate` pass in bmesh.
Slow way to avoid: stacking three booleans on the same object and applying each, which leaves
three sets of collapsed faces for the normal pass to fight.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.081 s, slow 0.234 s..


## Solidify a shell

`scripts/blender/cookbook/08_solidify.py`

Solidify a shell.

What it is for: a leather strap, a flag, a sail or a roof plate that was modelled flat needs
two sides and a rim. Solidify gives it thickness and the rim in one step.
Fast way: one `SOLIDIFY` modifier with `use_rim` and `use_even_offset`, applied once at the end
of the stack, and a small bevel after it on the rim edges.
Slow way to avoid: duplicating the faces in Edit mode, flipping the copy and bridging the rim
by hand for every plate.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.064 s, slow 0.194 s..


## Shrinkwrap (a strap or plate that follows a surface)

`scripts/blender/cookbook/09_shrinkwrap.py`

Shrinkwrap (a strap or plate that follows a surface).

What it is for: leather over a curved grip, a plate over an irregular rock, a band that must
touch the shape under it. Shrinkwrap projects the flat piece onto the target, so the strap
cannot float.
Fast way: one `SHRINKWRAP` modifier in `PROJECT` mode with a small offset, applied once, then
solidify. Model the strap flat, wrap it, done.
Slow way to avoid: placing the strap by hand with a bend deform and nudging vertices until it
stops floating — it never stops floating on every frame of the curve.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.008 s, slow 0.035 s..


## Simple Deform (bend, taper, twist)

`scripts/blender/cookbook/10_simple_deform.py`

Simple Deform (bend, taper, twist).

What it is for: a horn that curves, a plate that tapers toward the tip, a rope end that twists.
It is a cheap silhouette move: the mesh stays low and the shape reads.
Fast way: one `SIMPLE_DEFORM` modifier with `angle` or `factor` set, applied once at the end,
with the deform axis picked so the bend runs along the length.
Slow way to avoid: editing every loop by hand, or a Lattice you then have to keep in sync with
the mesh between revisions.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 0.007 s..


## Array (rivets, planks, chain links)

`scripts/blender/cookbook/11_array.py`

Array (rivets, planks, chain links).

What it is for: one rivet becomes forty; one plank becomes a deck. This is the difference
between a prop that reads as hand-made and one that reads as a single extruded slab.
Fast way: one `ARRAY` modifier with a fixed count and offset, applied once at the end, so the
rivet mesh is authored once and instanced by the modifier.
Slow way to avoid: `bpy.ops.mesh.primitive_cylinder_add` inside a loop, which is what the v1
pipeline did: one operator and one object per rivet, then a join of 40 objects.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.001 s, slow 0.025 s..


## Mirror

`scripts/blender/cookbook/12_mirror.py`

Mirror.

What it is for: half a pick head, half a hull, half a buckle. Model one side, mirror it, and
the silhouette is symmetric in one step. A mirror also doubles the detail density for free.
Fast way: one `MIRROR` modifier with `use_clip` and a merge threshold, applied once, with the
object's origin on the mirror plane.
Slow way to avoid: duplicating and mirroring the mesh by hand, which leaves a seam that has to
be welded again after every change.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.006 s, slow 0.028 s..


## Displacement from a texture (a procedural noise, no image file)

`scripts/blender/cookbook/13_displace_texture.py`

Displacement from a texture (a procedural noise, no image file).

What it is for: rock faces, rough-cast iron, bark and gravel get their surface from noise, not
from modelled bumps. It costs one modifier and no UVs when the texture is procedural.
Fast way: one `DISPLACE` modifier with a `CLOUDS` or `VORONOI` texture at a small strength,
applied once on a mesh with enough faces to carry it.
Slow way to avoid: sculpting the surface face by face, which multiplies the polygon count and
cannot be re-tuned to another asset.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.014 s..


## Geometry Nodes scatter (rivets, gravel, barnacles)

`scripts/blender/cookbook/14_gn_scatter.py`

Geometry Nodes scatter (rivets, gravel, barnacles).

What it is for: hundreds of small objects that must sit on a surface: rivets on a plate,
gravel on a path, barnacles on a hull. Geometry Nodes fills the surface with them in one
evaluation, with a seed, so the result is repeatable and costs one node tree.
Fast way: one `NODES` modifier on a Distribuite-on-Faces node group with a Distribute Points on
Faces node, an Instance on Points node and a fixed seed; apply once at the end.
Slow way to avoid: placing each rivet as its own object with an operator inside a Python loop.
The v1 pickaxe did that with 12 rivets and it was already the slowest part of the build.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.012 s, slow 0.044 s..


## Curve-based ropes and cables

`scripts/blender/cookbook/15_curve_ropes.py`

Curve-based ropes and cables.

What it is for: ropes, hawsers, lantern cables, chains and horn wraps. A curve with a round
bevel is one object and one sweep, and it follows any path you can describe with a few points.
Fast way: one `CURVE` object with `bevel_depth` set, a handful of control points, then
`to_mesh` once so the result is a normal mesh for the join.
Slow way to avoid: a torus per chain link, or a cylinder per rope segment. The old tideferry
rope was 14 cylinders.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.002 s, slow 0.015 s..


## Lathe a post (spin a profile)

`scripts/blender/cookbook/16_lathe_post.py`

Lathe a post (spin a profile).

What it is for: posts, bollards, candle-holders, bosses and the gem socket collar. A profile of
a dozen points spun 24 times gives a round, welded object whose every ring is a clean loop.
Fast way: one `bmesh.ops.spin` on a profile of edges, `use_merge=True`, then one
`remove_doubles` at the seam.
Slow way to avoid: stacking cylinders of different radii, which leaves internal caps that
z-fight and triples the face count.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.057 s, slow 0.004 s..


## Loft a blade or pick head

`scripts/blender/cookbook/17_loft_blade.py`

Loft a blade or pick head.

What it is for: the hammered pick head and the adze. A loft takes the real section at each
point along the arm — thick at the socket, a lens at the edge — so the silhouette is right and
the face count stays at four quads per section.
Fast way: build the rings in bmesh and bridge them with `bmesh.ops.bridge_loops` on the ring
pairs, or `bm.faces.new` per quad, then one bevel pass and one weighted-normal modifier.
Slow way to avoid: booleaning a stack of boxes into a head shape and then fixing the seams —
more faces, worse silhouette, and every change costs another boolean.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 0.003 s..


## Decimate plus weighted normals for LODs

`scripts/blender/cookbook/18_decimate_lod.py`

Decimate plus weighted normals for LODs.

What it is for: the 50% and 25% LODs Roblox wants for a prop that is seen from 10 m. The
silhouette holds, the face count drops, and the weighted normals keep the bevels reading.
Fast way: one `DECIMATE` modifier in COLLAPSE mode with `use_collapse_triangulate`, applied
once from a saved copy of the full mesh, then one Weighted Normal modifier.
Slow way to avoid: decimating the already-decimated mesh for the next tier, which compounds the
error, and hand-fixing the shading afterwards.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.081 s, slow 0.058 s..


## UV unwrap modes, with padding

`scripts/blender/cookbook/19_uv_unwrap.py`

UV unwrap modes, with padding.

What it is for: baked textures and vertex colours both need UVs. The rule is UVs inside 0-1,
no overlaps, 16 px padding at 1024 — so islands must be packed, not projected loosely.
Fast way: `bpy.ops.uv.smart_project` with `scale_to_bounds` for hard-surface plates, and
`cube_project` / `cylinder_project` for a barrel, a post or a rope. One call per object.
Seams: mark them by angle in one bmesh pass (`mark_seams`, 40 degrees) before an UNWRAP, so the
islands follow the real hard edges.
Slow way to avoid: marking seams by hand per plate; at 40 plates that is 40 decisions and it
still overlaps when two plates share a projection axis.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.018 s, slow 0.494 s..


## Vertex colours for Roblox

`scripts/blender/cookbook/20_vertex_colours.py`

Vertex colours for Roblox.

What it is for: cheap per-corner shading that survives the GLB and needs no texture: dirt in
the crevices, a gradient down a blade, a team colour on a pennant.
Fast way: one `BYTE_COLOR` attribute on the CORNER domain, written in a single loop over the
polygons, and `export_vertex_color="ACTIVE"` on the glTF export.
Slow way to avoid: a Vertex Paint mode pass with `bpy.ops.paint.*` per polygon, which needs a
3D view. The cheap shortcut (POINT domain, one value per vertex) is quicker here, and the
measured numbers below show that shortcut is faster — but Roblox imports it as flat grey, so
it is the wrong cheap route, not the fast one.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.045 s, slow 0.017 s..


## Multi-material join

`scripts/blender/cookbook/21_multi_material_join.py`

Multi-material join.

What it is for: one mesh with several looks — iron head, oak handle, leather wrap, brass band,
glowing gem. Roblox wants one mesh per pickaxe, so the looks live as material slots, not as
separate objects.
Fast way: join the parts into one bmesh, keep a slot index per face (`face.material_index`),
and append each material once to the joined mesh. The GLB keeps the slots.
Slow way to avoid: joining objects in the wrong order, which renumbers the slots and mixes the
looks, or keeping 14 objects and paying 14 draw calls for one prop.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.039 s..


## Roblox export settings (GLB, transforms applied, origin at the ground)

`scripts/blender/cookbook/22_roblox_export.py`

Roblox export settings (GLB, transforms applied, origin at the ground).

What it is for: handing Roblox a file it reads the same way every time: one mesh, one origin on
the floor, no leftover scale, textures packed, tangents on so the normal map works.
Fast way: `bpy.ops.export_scene.gltf` with `export_format="GLB"`, `use_selection=True`,
`export_apply=True`, `export_yup=True`, `export_image_format="AUTO"`, `export_tangents=True`,
`export_vertex_color="ACTIVE"`, and one `transform_apply` before it.
Slow way to avoid: exporting the whole scene (cameras, lights and helper empties ride along),
exporting with a scale on the object, or a `.gltf` + separate `.bin` and images, which Roblox
imports as an untextured mesh. The whole-scene export below is *quicker* in the numbers: it
skips the tangent pass. That is the trade — the fast route costs time to compute tangents and
buys a normal map that works in Roblox.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.127 s, slow 0.024 s..
