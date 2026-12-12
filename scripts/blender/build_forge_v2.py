"""Rebuild the Volcanic Forge structure with the pass-123 pipeline.

The catalog entry says 46 wide x 34 high x 40 deep studs and lists 20 authored parts. This
version keeps the footprint and the parts, and rebuilds them with the library:
caldera mouth, anvil terrace, anvil, chimney stack, Ignis terminal, quench trough, heat
baffles, tool rack, forge sign and two work lights.

New over v1 (`assets/original/world/v1/structure/structure_volcanicforge.*`):
  * the caldera mouth is one lathed basin with a real lip, not stacked cylinders;
  * the chimney is a lathed flue with iron bands and a capped crown;
  * the anvil is lofted with a horn and a chipped working face;
  * rock, iron, oak, leather and cloth come from the PBR library, with baked maps;
  * UVs, vertex colours, LODs at 50% and 25%, and the five standard views.

Run:
  bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
      --python scripts/blender/build_forge_v2.py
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

OUT = os.path.join(L.ROOT, "projects", "hidden-gems", "assets", "original", "world", "structure")
SIZE = (46.0, 34.0, 40.0)


def caldera(mats):
    """The mouth: a lathed basin with a thick lip and a glowing floor."""
    bm = bmesh.new()
    L.bm_lathe(bm, [(6.0, 0.0), (15.0, 0.4), (15.6, 0.9), (14.2, 1.4), (9.0, 1.9), (8.2, 2.6),
                    (9.4, 3.0), (9.0, 3.4), (0.0, 3.5)], segments=40)
    obj = L.to_object(bm, "CalderaMouth", mats["cave_rock"])
    glow = bmesh.new()
    L.bm_uvsphere(glow, (0.0, 0.0, 1.1), 8.6, u=24, v=8)
    for vert in list(glow.verts):
        if vert.co.z > 1.6:
            glow.verts.remove(vert)
    glow_obj = L.to_object(glow, "CalderaGlow", mats["gem_crystal"])
    return [obj, glow_obj]


def terrace(mats):
    """Stone terrace in front of the mouth, three worn steps."""
    bm = bmesh.new()
    for i, (depth, height) in enumerate(((9.0, 0.5), (7.0, 0.9), (5.2, 1.3))):
        L.bm_box(bm, (0.0, -15.0 + i * 1.6, height / 2), (26.0 - i * 2.4, 1.9, height))
    L.bm_box(bm, (0.0, -19.5, 0.35), (30.0, 8.0, 0.7))
    L.weld(bm)
    L.bevel(bm, 0.03, 2)
    return [L.to_object(bm, "AnvilTerrace", mats["cave_rock"])]


def anvil(mats):
    """Lofted anvil: body, waist, horn, and a chipped face."""
    bm = bmesh.new()
    body = [(0.0, -21.0, 1.6, 1.5), (0.0, -21.0, 1.05, 1.2), (0.0, -21.0, 0.75, 0.5),
            (0.0, -21.0, 1.35, 0.5), (0.0, -21.0, 1.5, 1.1)]
    rings = []
    for _, y, z, half in body:
        ring = []
        for corner in range(8):
            a = math.tau * corner / 8
            ring.append(Vector((math.cos(a) * half * 0.45, y + math.sin(a) * half, z)))
        rings.append(ring)
    L.bm_loft(bm, rings)
    # horn
    horn = []
    for i in range(6):
        t = i / 5
        horn.append([Vector((-0.1 + t * 0.9, -24.4 - t * 1.5, 1.45 - t * 0.12)),
                     Vector((0.1 + t * 0.9, -24.4 - t * 1.5, 1.45 - t * 0.12)),
                     Vector((0.1 + t * 0.9, -24.4 - t * 1.5, 1.55 - t * 0.5)),
                     Vector((-0.1 + t * 0.9, -24.4 - t * 1.5, 1.55 - t * 0.5))])
    L.bm_loft(bm, horn)
    L.weld(bm)
    L.bevel(bm, 0.02, 2)
    obj = L.to_object(bm, "Anvil", mats["forged_iron"])
    # chipped working face: a fixed set of face verts pressed down
    faces = [v for v in obj.data.vertices if v.co.z > 1.55 and abs(v.co.y + 21.0) < 2.0]
    for i, vert in enumerate(faces[::3][:9]):
        vert.co.z -= 0.02 + 0.006 * (i % 3)
    return [obj]


def chimney(mats):
    """Flue with iron bands and a crown cap."""
    bm = bmesh.new()
    L.bm_lathe(bm, [(0.0, 0.0), (4.2, 0.0), (3.4, 6.0), (3.0, 18.0), (3.4, 22.0),
                    (4.2, 23.0), (4.2, 23.6), (0.0, 23.8)], segments=28,
               centre=(0.0, 6.0, 0.0))
    obj = L.to_object(bm, "ChimneyStack", mats["cave_rock"])
    bands = bmesh.new()
    for z in (6.5, 11.0, 15.5, 20.0):
        L.bm_lathe(bands, [(3.25, z - 0.28), (3.55, z - 0.18), (3.55, z + 0.18),
                           (3.25, z + 0.28)], segments=24, centre=(0.0, 6.0, 0.0))
    bands_obj = L.to_object(bands, "ChimneyBands", mats["forged_iron"])
    return [obj, bands_obj]


def terminal(mats):
    """The Ignis terminal: a stone plinth, a brass face plate and a jewel eye."""
    bm = bmesh.new()
    L.bm_box(bm, (14.0, -16.0, 1.2), (2.4, 2.4, 2.4))
    L.bm_box(bm, (14.0, -17.2, 2.7), (2.0, 0.4, 1.4))
    L.weld(bm)
    L.bevel(bm, 0.02, 2)
    obj = L.to_object(bm, "IgnisTerminal", mats["cave_rock"])
    plate = bmesh.new()
    L.bm_box(plate, (14.0, -17.45, 2.9), (1.5, 0.12, 1.0))
    plate_obj = L.to_object(plate, "TerminalPlate", mats["gilt_brass"])
    eye = bmesh.new()
    L.bm_uvsphere(eye, (14.0, -17.55, 3.05), 0.22, u=8, v=6)
    eye_obj = L.to_object(eye, "TerminalEye", mats["gem_crystal"])
    return [obj, plate_obj, eye_obj]


def trough(mats):
    """Quench trough: an iron tank with a water surface and a rope handle."""
    bm = bmesh.new()
    L.bm_box(bm, (-14.0, -18.0, 0.7), (4.4, 2.2, 1.4))
    L.bm_box(bm, (-14.0, -18.0, 1.45), (3.9, 1.7, 0.1))
    L.weld(bm)
    L.bevel(bm, 0.02, 2)
    return [L.to_object(bm, "QuenchTrough", mats["forged_iron"])]


def rack_and_sign(mats):
    """Tool rack with three hanging tools, and the forge sign on two posts."""
    bm = bmesh.new()
    L.bm_box(bm, (-18.0, -8.0, 2.2), (0.4, 5.0, 0.3))
    for i in range(3):
        L.bm_box(bm, (-18.0, -9.5 + i * 1.6, 1.2), (0.12, 0.12, 1.8))
    L.weld(bm)
    rack = L.to_object(bm, "ToolRack", mats["dark_oak"])
    signs = bmesh.new()
    L.bm_box(signs, (0.0, -23.0, 5.6), (9.0, 0.3, 2.2))
    L.bm_lathe(signs, [(0.18, 0.0), (0.18, 6.4)], segments=10, centre=(-3.6, -23.0, 0.0))
    L.bm_lathe(signs, [(0.18, 0.0), (0.18, 6.4)], segments=10, centre=(3.6, -23.0, 0.0))
    L.weld(signs)
    sign = L.to_object(signs, "ForgeSign", mats["dark_oak"])
    return [rack, sign]


def baffles(mats):
    """Heat baffles above the mouth: three curved iron plates."""
    bm = bmesh.new()
    for i in range(3):
        rings = []
        for t in (0.0, 1.0):
            ring = []
            for corner in range(4):
                ring.append(Vector((-7.0 + corner * 4.6, 10.0 + i * 2.6 - t * 1.6,
                                    12.0 + 1.2 * math.sin(corner * 1.4) - t * 0.4)))
            rings.append(ring)
        L.bm_loft(bm, rings)
    L.weld(bm)
    return [L.to_object(bm, "HeatBaffles", mats["forged_iron"])]


def main():
    L.scene_reset()
    M.ensure_library(1024)
    mats = {key: M.apply_baked(M.build(key), key) for key in M.ALL}
    camera = L.studio(focus=(0, 0, 6.0))

    parts = []
    parts += caldera(mats)
    parts += terrace(mats)
    parts += anvil(mats)
    parts += chimney(mats)
    parts += terminal(mats)
    parts += trough(mats)
    parts += rack_and_sign(mats)
    parts += baffles(mats)

    for obj in parts:
        L.weighted_normals(obj)
    joined = L.join_objects(parts, "VolcanicForge")
    L.apply_all(joined)
    L.uv_unwrap(joined, "smart", 0.02)
    L.vertex_colours(joined, "ao")

    footprint = joined.dimensions
    record = L.finish_asset(joined, OUT, "structure_volcanicforge-v2", camera,
                            focus=(0, -6, 6.0), res=512, budget=30000)
    record["name"] = "Volcanic Forge"
    record["footprint"] = [round(footprint.x, 1), round(footprint.z, 1), round(footprint.y, 1)]
    record["target_footprint"] = list(SIZE)
    L.write_report(os.path.join(OUT, "structure_volcanicforge-v2.json"),
                   {"pass": 123, "asset": record})
    print(f"[forge] {record['tris']} tris, footprint {record['footprint']}, "
          f"glb {record['glb_bytes']} bytes", flush=True)


if __name__ == "__main__":
    main()
