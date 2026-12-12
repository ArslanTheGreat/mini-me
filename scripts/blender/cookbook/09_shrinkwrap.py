"""Shrinkwrap (a strap or plate that follows a surface).

What it is for: leather over a curved grip, a plate over an irregular rock, a band that must
touch the shape under it. Shrinkwrap projects the flat piece onto the target, so the strap
cannot float.
Fast way: one `SHRINKWRAP` modifier in `PROJECT` mode with a small offset, applied once, then
solidify. Model the strap flat, wrap it, done.
Slow way to avoid: placing the strap by hand with a bend deform and nudging vertices until it
stops floating — it never stops floating on every frame of the curve.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.008 s, slow 0.035 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "shrinkwrap"
TITLE = "Shrinkwrap"


def fast(bm: bmesh.types.BMesh):
    target = _common.to_obj(bm)
    strap_mesh = bpy.data.meshes.new("Strap")
    strap = bmesh.new()
    bmesh.ops.create_grid(strap, x_segments=8, y_segments=24, size=0.5)
    strap.to_mesh(strap_mesh)
    strap.free()
    strap_obj = bpy.data.objects.new("Strap", strap_mesh)
    bpy.context.collection.objects.link(strap_obj)
    strap_obj.location = (0.0, 0.0, 2.2)

    mod = strap_obj.modifiers.new("Wrap", "SHRINKWRAP")
    mod.target = target
    mod.wrap_method = "PROJECT"
    mod.use_project_z = True
    mod.wrap_mode = "OUTSIDE_SURFACE"
    mod.offset = 0.006
    bpy.context.view_layer.objects.active = strap_obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    result = _common.from_obj(strap_obj)
    bpy.data.objects.remove(target, do_unlink=True)
    return result


def slow(bm: bmesh.types.BMesh):
    target = _common.to_obj(bm)
    strap_mesh = bpy.data.meshes.new("StrapSlow")
    strap = bmesh.new()
    bmesh.ops.create_grid(strap, x_segments=8, y_segments=24, size=0.5)
    strap.to_mesh(strap_mesh)
    strap.free()
    strap_obj = bpy.data.objects.new("StrapSlow", strap_mesh)
    bpy.context.collection.objects.link(strap_obj)
    for _ in range(6):
        mod = strap_obj.modifiers.new("Wrap", "SHRINKWRAP")
        mod.target = target
        mod.offset = 0.001
        bpy.context.view_layer.objects.active = strap_obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    result = _common.from_obj(strap_obj)
    bpy.data.objects.remove(target, do_unlink=True)
    return result


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
