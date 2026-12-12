"""Simple Deform (bend, taper, twist).

What it is for: a horn that curves, a plate that tapers toward the tip, a rope end that twists.
It is a cheap silhouette move: the mesh stays low and the shape reads.
Fast way: one `SIMPLE_DEFORM` modifier with `angle` or `factor` set, applied once at the end,
with the deform axis picked so the bend runs along the length.
Slow way to avoid: editing every loop by hand, or a Lattice you then have to keep in sync with
the mesh between revisions.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.003 s, slow 0.007 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "simple_deform"
TITLE = "Simple Deform"


def fast(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    mod = obj.modifiers.new("Bend", "SIMPLE_DEFORM")
    mod.deform_method = "BEND"
    mod.deform_axis = "X"
    mod.angle = 0.7
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    """Twelve separate bends applied one after another: each one rebuilds the mesh."""
    obj = _common.to_obj(bm)
    for _ in range(12):
        mod = obj.modifiers.new("Bend", "SIMPLE_DEFORM")
        mod.deform_method = "BEND"
        mod.deform_axis = "X"
        mod.angle = 0.06
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
