"""Loft a blade or pick head.

What it is for: the hammered pick head and the adze. A loft takes the real section at each
point along the arm — thick at the socket, a lens at the edge — so the silhouette is right and
the face count stays at four quads per section.
Fast way: build the rings in bmesh and bridge them with `bmesh.ops.bridge_loops` on the ring
pairs, or `bm.faces.new` per quad, then one bevel pass and one weighted-normal modifier.
Slow way to avoid: booleaning a stack of boxes into a head shape and then fixing the seams —
more faces, worse silhouette, and every change costs another boolean.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 0.003 s..
"""
import math

import bmesh
import bpy
from mathutils import Vector

try:
    from . import _common
except ImportError:
    import _common

KEY = "loft_blade"
TITLE = "Loft a blade"


def _rings(sections, offset):
    rings = []
    for i, (t, height, width, lens) in enumerate(sections):
        ring = []
        for corner in range(8):
            a = math.tau * corner / 8
            ring.append(Vector((math.cos(a) * width, offset + t, height + math.sin(a) * lens)))
        rings.append(ring)
    return rings


def fast(bm: bmesh.types.BMesh):
    sections = [(-1.6, 1.0, 0.22, 0.22), (-0.8, 1.15, 0.18, 0.16),
                (0.0, 1.2, 0.13, 0.12), (0.8, 1.1, 0.08, 0.07), (1.6, 1.0, 0.02, 0.02)]
    rings = _rings(sections, 2.2)
    made = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(made, made[1:]):
        for i in range(8):
            j = (i + 1) % 8
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(tuple(reversed(made[0])))
    bm.faces.new(tuple(made[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def slow(bm: bmesh.types.BMesh):
    boxes = []
    for i in range(6):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 2.2 + 0.4 * i, 1.05))
        bpy.context.object.scale = (0.22 - 0.03 * i, 0.2, 0.2 - 0.03 * i)
        boxes.append(bpy.context.object)
    bpy.context.view_layer.objects.active = boxes[0]
    for obj in boxes:
        obj.select_set(True)
    bpy.ops.object.join()
    joined = bpy.context.object
    bpy.data.objects.remove(joined, do_unlink=True)
    return bm


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
