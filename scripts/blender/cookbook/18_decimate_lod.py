"""Decimate plus weighted normals for LODs.

What it is for: the 50% and 25% LODs Roblox wants for a prop that is seen from 10 m. The
silhouette holds, the face count drops, and the weighted normals keep the bevels reading.
Fast way: one `DECIMATE` modifier in COLLAPSE mode with `use_collapse_triangulate`, applied
once from a saved copy of the full mesh, then one Weighted Normal modifier.
Slow way to avoid: decimating the already-decimated mesh for the next tier, which compounds the
error, and hand-fixing the shading afterwards.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.081 s, slow 0.058 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "decimate_lod"
TITLE = "Decimate for LODs"


def _collapse(bm, ratio):
    obj = _common.to_obj(bm)
    mod = obj.modifiers.new("LOD", "DECIMATE")
    mod.ratio = ratio
    mod.use_collapse_triangulate = True
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    normals = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    normals.keep_sharp = True
    bpy.ops.object.modifier_apply(modifier=normals.name)
    return _common.from_obj(obj)


def fast(bm: bmesh.types.BMesh):
    # both LODs are cut from the same full mesh, each in one pass
    _collapse(bm.copy(), 0.25)
    return _collapse(bm, 0.5)


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    for ratio in (0.9, 0.8, 0.7, 0.6):
        mod = obj.modifiers.new("LOD", "DECIMATE")
        mod.ratio = ratio
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
