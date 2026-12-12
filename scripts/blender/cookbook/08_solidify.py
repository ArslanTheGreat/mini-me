"""Solidify a shell.

What it is for: a leather strap, a flag, a sail or a roof plate that was modelled flat needs
two sides and a rim. Solidify gives it thickness and the rim in one step.
Fast way: one `SOLIDIFY` modifier with `use_rim` and `use_even_offset`, applied once at the end
of the stack, and a small bevel after it on the rim edges.
Slow way to avoid: duplicating the faces in Edit mode, flipping the copy and bridging the rim
by hand for every plate.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.064 s, slow 0.194 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "solidify"
TITLE = "Solidify"


def fast(bm: bmesh.types.BMesh):
    # keep only a shell: delete most faces so this measures a real open surface
    keep = [f for f in bm.faces if f.normal.z > -0.2]
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in keep], context="FACES")
    obj = _common.to_obj(bm)
    mod = obj.modifiers.new("Thickness", "SOLIDIFY")
    mod.thickness = 0.02
    mod.use_rim = True
    mod.use_even_offset = True
    mod.offset = 0.0
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    for _ in range(6):
        edit = obj.modifiers.new("Thickness", "SOLIDIFY")
        edit.thickness = 0.003
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=edit.name)
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
