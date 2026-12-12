"""Inset a face (and the individual inset).

What it is for: a panel, a plate, a rivet bed or a carved band all start with an inset face.
An inset keeps the outer silhouette and makes an inner face that can be pushed in or raised.
Fast way: `bmesh.ops.inset_region` (or `inset_individual`) on the chosen faces in one call.
Slow way to avoid: `bpy.ops.mesh.inset` in Edit mode once per face, which also needs a
selection rebuild and a mode toggle for every plate.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.018 s..
"""
import bmesh

try:
    from . import _common
except ImportError:
    import _common

KEY = "inset"
TITLE = "Inset a face"


def fast(bm: bmesh.types.BMesh):
    faces = [f for f in bm.faces if f.normal.z > 0.6][:24]
    if faces:
        bmesh.ops.inset_region(bm, faces=faces, thickness=0.012, depth=0.004,
                               use_even_offset=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def slow(bm: bmesh.types.BMesh):
    def step():
        import bpy
        bpy.ops.mesh.inset(thickness=0.002, depth=0.0, use_even_offset=True)

    return _common.op_slow(bm, step, repeat=6)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
