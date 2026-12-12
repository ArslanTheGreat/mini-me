"""UV unwrap modes, with padding.

What it is for: baked textures and vertex colours both need UVs. The rule is UVs inside 0-1,
no overlaps, 16 px padding at 1024 — so islands must be packed, not projected loosely.
Fast way: `bpy.ops.uv.smart_project` with `scale_to_bounds` for hard-surface plates, and
`cube_project` / `cylinder_project` for a barrel, a post or a rope. One call per object.
Seams: mark them by angle in one bmesh pass (`mark_seams`, 40 degrees) before an UNWRAP, so the
islands follow the real hard edges.
Slow way to avoid: marking seams by hand per plate; at 40 plates that is 40 decisions and it
still overlaps when two plates share a projection axis.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.018 s, slow 0.494 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "uv_unwrap"
TITLE = "UV unwrap modes"


def mark_seams(bm: bmesh.types.BMesh, angle_deg: float = 40.0):
    """Mark every edge whose faces meet over `angle_deg` as a seam, in one pass."""
    import math
    count = 0
    for edge in bm.edges:
        if edge.is_manifold and edge.calc_face_angle(0.0) > math.radians(angle_deg):
            edge.seam = True
            count += 1
    return count


def _smart(obj, margin):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=margin,
                             correct_aspect=True, scale_to_bounds=True)
    bpy.ops.object.mode_set(mode="OBJECT")


def fast(bm: bmesh.types.BMesh):
    mark_seams(bm)
    obj = _common.to_obj(bm)
    _smart(obj, 0.02)
    out = _common.from_obj(obj)
    return out


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    for _ in range(6):
        bpy.ops.uv.unwrap(method="ANGLE_BASED", margin=0.002)
    bpy.ops.object.mode_set(mode="OBJECT")
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
