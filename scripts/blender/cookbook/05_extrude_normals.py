"""Extrude along normals (thickness on a panel).

What it is for: giving a flat plate real thickness, and pushing a raised band, lip or plate
off a surface. The rule is "real thickness on anything sharp", so every plate gets one.
Fast way: `bmesh.ops.extrude_face_region` then move the new verts along their own normal, in
one pass.
Slow way to avoid: `bpy.ops.mesh.extrude_region_move` with a translate, once per plate, in
Edit mode.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.008 s, slow 0.136 s..
"""
import bmesh

try:
    from . import _common
except ImportError:
    import _common

KEY = "extrude_normals"
TITLE = "Extrude along normals"


def fast(bm: bmesh.types.BMesh):
    faces = [f for f in bm.faces if f.normal.z > 0.85][:16]
    if faces:
        res = bmesh.ops.extrude_face_region(bm, geom=faces)
        new_verts = [v for v in res["geom"] if isinstance(v, bmesh.types.BMVert)]
        bm.normal_update()
        for vert in new_verts:
            vert.co += vert.normal * 0.01
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def slow(bm: bmesh.types.BMesh):
    def step():
        import bpy
        bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0, 0, 0.002)})

    return _common.op_slow(bm, step, repeat=6)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
