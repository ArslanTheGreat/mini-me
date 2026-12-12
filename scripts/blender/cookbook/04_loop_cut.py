"""Loop cut (edges bisected where the mesh bends).

What it is for: one extra ring of geometry where a shape bends or a grip wraps, so the bend
is not a single crease. This is the "edge loops where it bends" rule.
Fast way: `bmesh.ops.bisect_plane` on the chosen ring, or `bmesh.ops.subdivide_edges` with a
cut count — one call for every ring at once.
Slow way to avoid: `bpy.ops.mesh.loopcut_slide` per ring, which needs a mouse context in the
3D view and a mode toggle; in background mode it also fails without an area override.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 5.670 s..
"""
import bmesh
from mathutils import Vector

try:
    from . import _common
except ImportError:
    import _common

KEY = "loop_cut"
TITLE = "Loop cut"


def fast(bm: bmesh.types.BMesh):
    edges = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 0.2][:64]
    if edges:
        bmesh.ops.subdivide_edges(bm, edges=edges, cuts=1, use_grid_fill=True)
    return bm


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)

    def step():
        import bpy
        bpy.ops.mesh.subdivide(number_cuts=1, smoothness=0.0)

    return _common.op_slow(bm, step, repeat=4)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
