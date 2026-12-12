"""Rebuild the Tideferry with the pass-123 pipeline.

The v1 boat is kept under `assets/original/tideferry/v1/`. This version:
  * lofts the hull as one watertight shell with a real keel and a raised sheer, instead of
    stacked boxes and a flat deck;
  * lays the deck as an array of planks (one plank, one modifier), not 18 separate objects;
  * runs every rope as one curve sweep, and the iron bands as lathed rings;
  * carries the PBR library (dark oak, forged iron, salted rope, cloth, gem crystal);
  * has UVs, baked maps, LODs at 50% and 25%, and the five standard views.

Run:
  bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
      --python scripts/blender/build_tideferry_v2.py
"""
from __future__ import annotations

import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import blend_lib as L  # noqa: E402
import materials as M  # noqa: E402

OUT = os.path.join(L.ROOT, "projects", "hidden-gems", "assets", "original", "tideferry")
LENGTH = 13.0
BEAM = 3.4
DEPTH = 1.35


def hull():
    """A lofted shell: sections along the length, each an arc from gunwale to keel and back."""
    bm = bmesh.new()
    rings = []
    for i in range(13):
        t = i / 12
        x = -LENGTH / 2 + t * LENGTH
        width = BEAM * (0.35 + 0.65 * math.sin(math.pi * min(1.0, t * 1.08)) ** 0.7)
        if t > 0.86:  # the bow draws in to a stem
            width *= (1.0 - (t - 0.86) * 4.2)
        ring = []
        for j in range(10):
            u = j / 9
            a = math.pi * u
            y = -math.cos(a) * width / 2
            z = -math.sin(a) * DEPTH * (0.55 + 0.45 * math.sin(math.pi * t))
            ring.append(Vector((x, y, z)))
        rings.append(ring)
    L.bm_loft(bm, rings, cap_start=True, cap_end=True)
    # sheer strake: a proud rail along both gunwales
    for side in (-1, 1):
        rail = []
        for i in range(13):
            t = i / 12
            x = -LENGTH / 2 + t * LENGTH
            width = BEAM * (0.35 + 0.65 * math.sin(math.pi * min(1.0, t * 1.08)) ** 0.7)
            rail.append(Vector((x, side * width * 0.47, 0.06 + 0.1 * math.sin(math.pi * t))))
        for i in range(len(rail) - 1):
            a, b = rail[i], rail[i + 1]
            L.bm_box(bm, ((a.x + b.x) / 2, (a.y + b.y) / 2, a.z), (abs(b.x - a.x) + 0.02, 0.09, 0.12))
    L.weld(bm, 1e-3)
    L.bevel(bm, 0.012, 2)
    return bm


def deck():
    """One plank instanced by an array, 11 planks across the beam."""
    bm = bmesh.new()
    L.bm_box(bm, (0.0, 0.0, 0.0), (LENGTH * 0.86, 0.26, 0.05))
    obj = L.to_object(bm, "Plank", None)
    mod = obj.modifiers.new("Planks", "ARRAY")
    mod.count = 11
    mod.use_relative_offset = False
    mod.use_constant_offset = True
    mod.constant_offset_displace = (0.0, 0.285, 0.0)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.location = (0.0, -1.42, 0.02)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
    return obj


def mast_and_boom(mats):
    bm = bmesh.new()
    L.bm_lathe(bm, [(0.0, 0.0), (0.10, 0.0), (0.085, 2.6), (0.07, 3.6), (0.0, 3.7)], segments=14)
    obj = L.to_object(bm, "Mast", mats["dark_oak"])
    boom = bmesh.new()
    L.bm_cylinder(boom, (0.0, 0.0, 0.0), 0.06, 3.0, segments=10, axis="X")
    boom_obj = L.to_object(boom, "Boom", mats["dark_oak"])
    boom_obj.location = (0.0, -1.3, 2.5)
    bpy.context.view_layer.objects.active = boom_obj
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
    return [obj, boom_obj]


def sail(mats):
    """A lofted sail panel with solidify, so it reads from both sides and has a belly."""
    bm = bmesh.new()
    rings = []
    for i in range(9):
        t = i / 8
        z = 2.55 + t * 2.6
        span = 2.4 * (1.0 - t * 0.75)
        belly = 0.22 * math.sin(math.pi * t)
        rings.append([Vector((0.0, -1.32 + belly, z)),
                      Vector((0.0, -1.32 - span + belly, z)),
                      Vector((0.0, -1.32 - span + belly * 0.4, z - 0.18)),
                      Vector((0.0, -1.32 + belly * 0.4, z - 0.18))])
    L.bm_loft(bm, rings)
    obj = L.to_object(bm, "Sail", mats["cloth"])
    mod = obj.modifiers.new("Thickness", "SOLIDIFY")
    mod.thickness = 0.02
    mod.use_rim = True
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj


def ropes(mats):
    """Three curve sweeps: forestay, backstay and the mooring line."""
    objs = []
    paths = (
        ([Vector((0, -1.30, 5.25)), Vector((0, -5.2, 0.2)), Vector((0, -6.2, 0.0))], 0.022),
        ([Vector((0, 0.05, 5.20)), Vector((0, 5.4, 0.15))], 0.020),
        ([Vector((0, -1.4, 2.4)), Vector((0.6, -2.6, 1.4)), Vector((2.4, -3.4, 0.6))], 0.030),
    )
    for index, (points, radius) in enumerate(paths):
        curve = bpy.data.curves.new("Rope%d" % index, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = radius
        curve.bevel_resolution = 2
        curve.resolution_u = 3
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(points) - 1)
        for point, co in zip(spline.bezier_points, points):
            point.co = co
            point.handle_left_type = "AUTO"
            point.handle_right_type = "AUTO"
        obj = bpy.data.objects.new("Rope%d" % index, curve)
        bpy.context.collection.objects.link(obj)
        obj.data.materials.append(mats["salted_rope"])
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.convert(target="MESH")
        objs.append(bpy.context.object)
    return objs


def fittings(mats):
    """Iron bands round the mast, a lantern on the bow post, and a gem in the lantern."""
    bm = bmesh.new()
    for z in (0.55, 1.7, 2.9):
        L.bm_lathe(bm, [(0.10, z - 0.05), (0.125, z - 0.03), (0.125, z + 0.03), (0.10, z + 0.05)],
                   segments=16)
    L.bm_lathe(bm, [(0.0, 0.0), (0.16, 0.0), (0.16, 0.30), (0.26, 0.34), (0.26, 0.42),
                    (0.0, 0.44)], segments=12, centre=(0.0, -4.4, 0.55))
    obj = L.to_object(bm, "Ironwork", mats["forged_iron"])
    gem = bmesh.new()
    L.bm_uvsphere(gem, (0.0, -4.4, 1.00), 0.13, u=6, v=4)
    gem_obj = L.to_object(gem, "LanternGem", mats["gem_crystal"])
    return [obj, gem_obj]


def main():
    L.scene_reset()
    M.ensure_library(1024)
    mats = {key: M.apply_baked(M.build(key), key) for key in M.ALL}
    camera = L.studio(focus=(0, 0, 1.0))

    parts = [L.to_object(hull(), "Hull", mats["dark_oak"])]
    planks = deck()
    planks.data.materials.append(mats["dark_oak"])
    parts.append(planks)
    parts += mast_and_boom(mats)
    parts.append(sail(mats))
    parts += ropes(mats)
    parts += fittings(mats)
    keel_bm = bmesh.new()
    L.bm_box(keel_bm, (0.0, 0.0, -1.34), (LENGTH * 0.8, 0.12, 0.20))
    parts.append(L.to_object(keel_bm, "Keel", mats["forged_iron"]))

    for obj in parts:
        L.weighted_normals(obj)
    joined = L.join_objects(parts, "Tideferry")
    L.apply_all(joined)
    L.uv_unwrap(joined, "smart", 0.02)
    L.vertex_colours(joined, "ao")

    record = L.finish_asset(joined, OUT, "tideferry-v2", camera, focus=(0, 0, 1.2), res=512,
                            budget=20000)
    record["name"] = "Tideferry"
    L.write_report(os.path.join(OUT, "manifest-v2.json"), {"pass": 123, "asset": record})
    print(f"[tideferry] {record['tris']} tris, glb {record['glb_bytes']} bytes", flush=True)


if __name__ == "__main__":
    main()
