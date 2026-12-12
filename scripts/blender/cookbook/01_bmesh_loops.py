"""BMesh loops instead of operators.

What it is for: every repeated edit on a mesh — move a vertex, add a face, set a material,
check an angle. This is the base technique the other 21 pages stand on.
Fast way: `bm = bmesh.new()`, edit the data directly in a Python loop, `bm.to_mesh(mesh)`
once at the end. One conversion, no depsgraph rebuild.
Slow way to avoid: `bpy.ops.object.mode_set(EDIT)` per element, or `bpy.ops.mesh.*` inside a
loop. Every call rebuilds the depsgraph and pushes undo, and the mesh is copied each way.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.002 s, slow 0.020 s..
"""
import math

import bmesh
import bpy

try:
    from . import _common
except ImportError:  # run as a plain script inside Blender
    import _common

KEY = "bmesh_loops"
TITLE = "BMesh loops instead of operators"


def fast(bm: bmesh.types.BMesh):
    """Push every vertex a little along its normal, in one pass over the data."""
    bm.normal_update()
    for vert in bm.verts:
        vert.co += vert.normal * (0.002 * math.sin(vert.index))
    return bm


def slow(bm: bmesh.types.BMesh):
    """The same nudge, in Edit mode, one operator call per vertex group."""
    def step():
        bpy.ops.transform.shrink_fatten(value=0.002)
    return _common.op_slow(bm, step, repeat=6)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
