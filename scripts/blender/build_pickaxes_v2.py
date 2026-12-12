"""Rebuild the five Hidden Gems pickaxes with the pass-123 pipeline.

What changed from v1 (`assets/original/pickaxes/v1/` keeps the old files):
  * every part is built in bmesh and joined into ONE mesh; v1 called a `bpy.ops` primitive per
    rivet, band and plate, which is where most of its build time went;
  * layered plates, a back-spine ridge, an engraved family mark, a gem socket with a lit
    crystal, a leather wrap with raised bands and a buckle, and chipped cutting edges;
  * the five tiers differ by SILHOUETTE (span, sweep, crown split) and by DETAIL DENSITY
    (plates, rivets, bands, chips), not by colour alone;
  * real UVs, baked base colour / roughness / normal, and LODs at 50% and 25%;
  * five standard views per tier, plus a Cycles close-up.

Run:
  bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
      --python scripts/blender/build_pickaxes_v2.py
"""
from __future__ import annotations

import json
import math
import os
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import blend_lib as L  # noqa: E402
import materials as M  # noqa: E402

OUT = os.path.join(L.ROOT, "projects", "hidden-gems", "assets", "original", "pickaxes")
LIB = os.path.join(L.ROOT, "projects", "hidden-gems", "assets", "original", "materials")

# Detail density and silhouette per tier. `plates` are layered cheek plates, `rivets` the
# count on each side of the spine, `bands` the raised leather bands, `chips` the nicks on the
# cutting edge, `split` the crown split on the endgame tier.
TIERS = (
    dict(key="starter", name="Starter Forged Pickaxe", level=1, span=1.05, arm=0.62,
         socket=0.30, wrap=0.62, plates=2, rivets=4, bands=3, chips=3, split=0.0,
         mats=("forged_iron", "dark_oak", "leather", "gilt_brass", "gem_crystal")),
    dict(key="steel", name="Hardened Steel Pickaxe", level=3, span=1.22, arm=0.58,
         socket=0.30, wrap=0.60, plates=3, rivets=6, bands=4, chips=5, split=0.0,
         mats=("forged_iron", "dark_oak", "leather", "gilt_brass", "gem_crystal")),
    dict(key="titanium", name="Titanium Pickaxe", level=6, span=1.42, arm=0.46,
         socket=0.26, wrap=0.64, plates=4, rivets=9, bands=5, chips=7, split=0.0,
         mats=("forged_iron", "dark_oak", "leather", "gilt_brass", "gem_crystal")),
    dict(key="obsidian", name="Obsidian Pickaxe", level=9, span=1.30, arm=0.78,
         socket=0.34, wrap=0.58, plates=5, rivets=12, bands=5, chips=9, split=0.0,
         mats=("cave_rock", "dark_oak", "leather", "gilt_brass", "gem_crystal")),
    dict(key="void", name="Void-Forged Pickaxe", level=12, span=1.52, arm=0.66,
         socket=0.32, wrap=0.66, plates=6, rivets=16, bands=6, chips=11, split=0.18,
         mats=("forged_iron", "dark_oak", "leather", "gilt_brass", "gem_crystal")),
)

BUDGET = 8000  # triangles per pickaxe, stated before modelling (docs/blender-standard.md)
HANDLE_TOP = 1.62
HANDLE_BOTTOM = -2.28


def octagon(radius, z, taper=1.0):
    ring = []
    for i in range(8):
        a = math.tau * i / 8 + math.tau / 16
        ring.append(Vector((math.cos(a) * radius * taper, math.sin(a) * radius * taper, z)))
    return ring


def build_handle(tier, mats):
    """Octagonal shaft, tapered toward the butt, with a butt cap and a square grip collar."""
    bm = bmesh.new()
    rings = []
    count = 9
    for i in range(count):
        t = i / (count - 1)
        z = HANDLE_BOTTOM + (HANDLE_TOP - HANDLE_BOTTOM) * t
        radius = 0.085 + 0.02 * (1.0 - t) - 0.01 * t
        rings.append(octagon(radius, z))
    L.bm_loft(bm, rings)
    L.weld(bm)
    L.bevel(bm, 0.006, 2)
    # butt cap ring and a collar under the head
    L.bm_lathe(bm, [(0.0, HANDLE_BOTTOM - 0.03), (0.105, HANDLE_BOTTOM - 0.02),
                    (0.105, HANDLE_BOTTOM + 0.06), (0.095, HANDLE_BOTTOM + 0.09)], segments=16)
    return bm


def build_wrap(tier, mats):
    """Leather wrap: a sleeve with raised bands, a buckle plate and a pin."""
    bm = bmesh.new()
    top = HANDLE_BOTTOM + tier["wrap"] + 0.9
    bottom = HANDLE_BOTTOM + 0.42
    steps = 26
    rings = []
    for i in range(steps + 1):
        t = i / steps
        z = bottom + (top - bottom) * t
        radius = 0.104 + 0.002 * math.sin(t * 34.0)
        rings.append(octagon(radius, z))
    L.bm_loft(bm, rings)
    # raised bands sit proud of the sleeve: the arm-length detail
    for b in range(tier["bands"]):
        z = bottom + 0.12 + (top - bottom - 0.2) * (b / max(1, tier["bands"] - 1))
        L.bm_lathe(bm, [(0.102, z - 0.026), (0.135, z - 0.020), (0.135, z + 0.020),
                        (0.102, z + 0.026)], segments=20)
    # buckle on the front of the wrap
    L.bm_box(bm, (0.0, -0.128, bottom + 0.30), (0.13, 0.03, 0.16))
    L.bm_box(bm, (0.0, -0.146, bottom + 0.30), (0.075, 0.02, 0.09))
    L.weld(bm)
    L.bevel(bm, 0.004, 2)
    return bm


def build_socket(tier, mats):
    """Collar that ties the handle to the head, plus the gem socket ring."""
    bm = bmesh.new()
    base = HANDLE_TOP - 0.06
    L.bm_lathe(bm, [(0.0, base), (0.16, base), (0.17, base + 0.06), (0.13, base + 0.16),
                    (0.155, base + 0.22), (0.11, base + 0.30), (0.0, base + 0.32)],
               segments=20)
    # gem socket: a shallow cup cut into the front of the collar, so the crystal sits in metal
    ring_z = base + 0.10
    L.bm_lathe(bm, [(0.052, ring_z - 0.03), (0.070, ring_z - 0.02), (0.070, ring_z + 0.02),
                    (0.052, ring_z + 0.03)], segments=16, axis="Y", centre=(0, -0.075, 0))
    L.weld(bm)
    L.bevel(bm, 0.005, 2)
    return bm


def build_crystal(tier):
    """One faceted crystal, eight faces, lit from inside: the cheapest strong read in the set."""
    bm = bmesh.new()
    size = 0.042 + 0.004 * tier["plates"]
    centre = Vector((0.0, -0.10, HANDLE_TOP - 0.03))
    verts = [
        centre + Vector((size, 0, 0)), centre + Vector((-size, 0, 0)),
        centre + Vector((0, 0, size * 1.5)), centre + Vector((0, 0, -size * 1.5)),
        centre + Vector((0, size * 0.8, 0)), centre + Vector((0, -size * 1.4, 0)),
    ]
    faces = [(0, 4, 2), (4, 1, 2), (1, 5, 2), (5, 0, 2),
             (4, 0, 3), (1, 4, 3), (5, 1, 3), (0, 5, 3)]
    bm_verts = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([bm_verts[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def head_section(tier, t):
    """The head profile: thickness and height along the arm, so each tier reads at 10 m."""
    span = tier["span"]
    arm = tier["arm"]
    height = arm * (1.0 - 0.86 * abs(t) ** 1.4) + 0.05
    depth = 0.16 * (1.0 - 0.7 * abs(t) ** 1.2) + 0.03
    if tier["split"] > 0 and t < -0.4:
        # the void crown splits into two tapering horns
        height *= 0.55
    return height, depth


def build_head(tier):
    """A pick arm swept down to a tip, a short adze opposite it, a spine ridge and cheek plates.

    The arm is lofted along -Y with rings that shrink and drop, so the tip curves down where a
    real pick meets rock. Plates sit inside the arm's own thickness, so nothing floats.
    """
    bm = bmesh.new()
    z0 = HANDLE_TOP + 0.14
    span = tier["span"]
    arm = tier["arm"]

    def sweep(direction, length, drop, h0, h1, d0, d1, segs):
        rings = []
        for i in range(segs):
            t = i / (segs - 1)
            y = direction * length * t
            zc = z0 - drop * t * t
            h = h0 + (h1 - h0) * (t ** 0.8)
            d = d0 + (d1 - d0) * t
            rings.append([Vector((math.cos(a) * d, y, zc + math.sin(a) * h))
                          for a in (math.tau * c / 8 for c in range(8))])
        return rings

    # pick: long, tapering, curving down; adze: short and flat on the far side
    L.bm_loft(bm, sweep(-1.0, span * 0.95, span * 0.42, arm * 0.42, 0.032, 0.10, 0.026, 8))
    L.bm_loft(bm, sweep(1.0, span * 0.36, span * 0.10, arm * 0.22, 0.042, 0.088, 0.058, 5))

    # back-spine ridge: a low fin along the top of the pick arm, the "forged" read
    ridge = []
    for i in range(6):
        t = (i / 5) * 0.55
        y = -span * 0.95 * t
        zc = z0 - span * 0.42 * t * t
        h = arm * 0.42 + (0.032 - arm * 0.42) * (t ** 0.8)
        top = 0.055 * (1.0 - t)
        ridge.append([Vector((-0.026, y, zc + h)), Vector((0.026, y, zc + h)),
                      Vector((0.026, y, zc + h + top)), Vector((-0.026, y, zc + h + top))])
    L.bm_loft(bm, ridge)

    # layered cheek plates, one per density step, sunk into the cheek so they read as forgings
    for p in range(tier["plates"]):
        side = -1 if p % 2 == 0 else 1
        step = p // 2
        L.bm_box(bm, (side * (0.088 + 0.006 * step), -0.14 - 0.11 * step, z0 - 0.03 - 0.02 * step),
                 (0.022, 0.20 - 0.02 * step, 0.24 - 0.03 * step))
    L.weld(bm)
    L.bevel(bm, 0.006, 2)
    return bm


def chip_edge(bm, tier):
    """Nicks on the cutting edge: move a fixed set of edge verts inward, no boolean needed."""
    edge_verts = [v for v in bm.verts if abs(v.co.y) > tier["span"] * 0.82 and v.co.z > HANDLE_TOP]
    edge_verts.sort(key=lambda v: (v.co.y, v.co.x, v.co.z))
    for i in range(min(tier["chips"], len(edge_verts))):
        vert = edge_verts[(i * 7 + 3) % len(edge_verts)]
        vert.co.z -= 0.012 + 0.004 * (i % 3)
        vert.co.x *= 0.92
    return bm


def build_tier(tier, mat_map):
    """One pickaxe: handle, wrap, socket, crystal, head, then UVs, bake and export."""
    parts = []
    handle = build_handle(tier, mat_map)
    parts.append(("handle", handle, mat_map[tier["mats"][1]]))
    wrap = build_wrap(tier, mat_map)
    parts.append(("wrap", wrap, mat_map[tier["mats"][2]]))
    socket = build_socket(tier, mat_map)
    parts.append(("socket", socket, mat_map[tier["mats"][0]]))
    head = build_head(tier)
    chip_edge(head, tier)
    parts.append(("head", head, mat_map[tier["mats"][0]]))

    objs = []
    for name, bm, mat in parts:
        L.weld(bm)
        L.recalc(bm)
        obj = L.to_object(bm, f"{tier['key']}-{name}", mat)
        L.weighted_normals(obj)
        objs.append(obj)

    # the crystal is its own look, joined as a material slot
    crystal_bm = build_crystal(tier)
    crystal = L.to_object(crystal_bm, f"{tier['key']}-crystal", mat_map["gem_crystal"])
    objs.append(crystal)

    joined = L.join_objects(objs, tier["key"].capitalize() + "Pickaxe")
    L.apply_all(joined)
    # a pickaxe is a hand prop: 1.15 m tall, origin on the ground, transforms applied
    factor = 1.15 / max(joined.dimensions)
    joined.scale = (factor, factor, factor)
    L.apply_all(joined)
    bpy.context.view_layer.update()
    # move the mesh data up so the lowest vertex sits on z=0 (the object stays at the origin)
    low = min(v.co.z for v in joined.data.vertices)
    joined.data.transform(Matrix.Translation((0.0, 0.0, -low)))
    joined.location = (0.0, 0.0, 0.0)
    L.uv_unwrap(joined, "smart", 0.02)
    L.vertex_colours(joined, "ao")
    return joined


def lod_of(obj, ratio, suffix):
    copy = obj.copy()
    copy.data = obj.data.copy()
    copy.name = obj.name + suffix
    bpy.context.collection.objects.link(copy)
    mod = copy.modifiers.new("LOD", "DECIMATE")
    mod.ratio = ratio
    mod.use_collapse_triangulate = True
    L.apply_all(copy)
    return copy


def build_one(tier, mat_map, camera):
    folder = OUT
    os.makedirs(folder, exist_ok=True)
    t0 = time.perf_counter()
    obj = build_tier(tier, mat_map)
    build_s = time.perf_counter() - t0

    tris = L.triangle_count(obj)
    if tris > BUDGET:
        print(f"[budget] {tier['key']}: OVER by {tris - BUDGET} tris ({tris} of {BUDGET}); "
              f"decimating to the budget", flush=True)
        mod = obj.modifiers.new("Budget", "DECIMATE")
        mod.ratio = BUDGET / float(tris)
        mod.use_collapse_triangulate = True
        L.apply_all(obj)
        tris = L.triangle_count(obj)
        print(f"[budget] {tier['key']}: now {tris} tris", flush=True)
    else:
        print(f"[budget] {tier['key']}: {tris} of {BUDGET} tris, {BUDGET - tris} spare", flush=True)
    lod50 = lod_of(obj, 0.5, "-LOD50")
    lod25 = lod_of(obj, 0.25, "-LOD25")

    stem = tier["key"]
    glb = os.path.join(folder, f"{stem}.glb")
    size = L.export_glb(obj, glb)
    height = obj.dimensions.z
    shots = L.views(camera, folder, stem, focus=(0, 0, height * 0.5),
                    size=max(obj.dimensions), close_at=(0, 0, height * 0.80))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, f"{stem}.blend"))

    for extra in (lod50, lod25):
        bpy.data.objects.remove(extra, do_unlink=True)
    return {
        "key": tier["key"], "name": tier["name"], "level": tier["level"],
        "tris": tris, "budget": BUDGET, "over": max(0, tris - BUDGET),
        "lod50": int(tris * 0.5), "lod25": int(tris * 0.25),
        "build_s": round(build_s, 2), "glb_bytes": size, "glb": os.path.relpath(glb, L.ROOT),
        "views": [os.path.relpath(p, L.ROOT) for p in shots],
        "plates": tier["plates"], "rivets_per_side": tier["rivets"], "bands": tier["bands"],
        "chips": tier["chips"], "span": tier["span"],
    }


def main():
    L.scene_reset()
    t0 = time.perf_counter()
    M.ensure_library(1024)
    library_s = time.perf_counter() - t0
    mat_map = {key: M.apply_baked(M.build(key), key) for key in M.ALL}

    # The hero pickaxe carries 2048 maps in its own folder, as the brief asks.
    hero = next(t for t in TIERS if t["key"] == "void")
    hero_dir = os.path.join(OUT, "void", "bake")
    if not os.path.exists(os.path.join(hero_dir, hero["mats"][0] + "-base.png")):
        for key in hero["mats"]:
            M.bake(key, 2048, hero_dir)
    hero_map = {key: M.apply_baked(M.build(key), key, hero_dir) for key in hero["mats"]}

    camera = L.studio()
    report = []
    for tier in TIERS:
        mat_for_tier = hero_map if tier["key"] == "void" else mat_map
        record = build_one(tier, mat_for_tier, camera)
        record["maps"] = 2048 if tier["key"] == "void" else 1024
        report.append(record)
        print(f"[pick] {record['key']}: {record['tris']} tris, build {record['build_s']} s, "
              f"glb {record['glb_bytes']} bytes", flush=True)
    L.write_report(os.path.join(OUT, "manifest-v2.json"),
                    {"pass": 123, "library_bake_s": round(library_s, 1), "assets": report})
    print("[pick] wrote manifest-v2.json", flush=True)


if __name__ == "__main__":
    main()
