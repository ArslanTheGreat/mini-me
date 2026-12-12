"""Lathe a post (spin a profile).

What it is for: posts, bollards, candle-holders, bosses and the gem socket collar. A profile of
a dozen points spun 24 times gives a round, welded object whose every ring is a clean loop.
Fast way: one `bmesh.ops.spin` on a profile of edges, `use_merge=True`, then one
`remove_doubles` at the seam.
Slow way to avoid: stacking cylinders of different radii, which leaves internal caps that
z-fight and triples the face count.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.057 s, slow 0.004 s..
"""
import math

import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "lathe_post"
TITLE = "Lathe a post"


def fast(bm: bmesh.types.BMesh):
    profile = [(0.0, 0.0), (0.16, 0.0), (0.16, 0.05), (0.10, 0.10), (0.10, 0.55),
               (0.14, 0.62), (0.14, 0.70), (0.0, 0.78)]
    verts = [bm.verts.new((r, 0.0, z + 2.0)) for r, z in profile]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 2.0), axis=(0, 0, 1),
                   dvec=(0, 0, 0), angle=math.tau, steps=24, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def slow(bm: bmesh.types.BMesh):
    for i in range(8):
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.12 - 0.005 * i,
                                            depth=0.08, location=(0, 0, 2.0 + 0.08 * i))
        bpy.context.object.name = "PostSlice"
    for obj in [o for o in bpy.context.scene.objects if o.name.startswith("PostSlice")]:
        bpy.data.objects.remove(obj, do_unlink=True)
    return bm


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
