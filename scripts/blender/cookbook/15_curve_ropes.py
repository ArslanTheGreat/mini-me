"""Curve-based ropes and cables.

What it is for: ropes, hawsers, lantern cables, chains and horn wraps. A curve with a round
bevel is one object and one sweep, and it follows any path you can describe with a few points.
Fast way: one `CURVE` object with `bevel_depth` set, a handful of control points, then
`to_mesh` once so the result is a normal mesh for the join.
Slow way to avoid: a torus per chain link, or a cylinder per rope segment. The old tideferry
rope was 14 cylinders.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.002 s, slow 0.015 s..
"""
import bmesh
import bpy
from mathutils import Vector

try:
    from . import _common
except ImportError:
    import _common

KEY = "curve_ropes"
TITLE = "Curve-based ropes"


def fast(bm: bmesh.types.BMesh):
    curve = bpy.data.curves.new("Rope", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.03
    curve.bevel_resolution = 2
    curve.resolution_u = 4
    spline = curve.splines.new("BEZIER")
    points = [Vector((-1.2, 0.0, 1.0)), Vector((-0.4, 0.3, 1.6)), Vector((0.4, -0.2, 1.2)),
              Vector((1.2, 0.1, 1.7))]
    spline.bezier_points.add(len(points) - 1)
    for point, co in zip(spline.bezier_points, points):
        point.co = co
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    obj = bpy.data.objects.new("Rope", curve)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    segments = []
    for i in range(24):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.03, depth=0.12,
                                            location=(-1.2 + 0.1 * i, 0.02 * (i % 3), 1.2))
        segments.append(bpy.context.object)
    for obj in segments:
        bpy.data.objects.remove(obj, do_unlink=True)
    return bm


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
