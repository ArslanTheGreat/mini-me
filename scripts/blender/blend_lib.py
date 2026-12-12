"""Shared helpers for the upgraded headless Blender pipeline (pass 123).

Everything here builds geometry with bmesh, never with `bpy.ops.mesh.primitive_*` inside a
loop: an operator call rebuilds the depsgraph and the undo stack, and on a 10k-face mesh that
is the difference between milliseconds and seconds (see docs/blender-cookbook.md).

Conventions, unchanged from the v1 builders:
  * one Blender unit is one Roblox stud;
  * the model is authored along Z, which the glTF export maps to Roblox Y;
  * the origin sits at the ground, and transforms are applied before export.
"""
from __future__ import annotations

import json
import math
import os
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


# --------------------------------------------------------------------------- timing
class timer:
    """Wall clock for one build step; prints so the log reads as a budget."""

    def __init__(self, label: str):
        self.label = label

    def __enter__(self):
        self.t0 = time.perf_counter()
        return self

    def __exit__(self, *exc):
        self.seconds = time.perf_counter() - self.t0
        print(f"[time] {self.label}: {self.seconds:.2f} s", flush=True)
        return False


def scene_reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    return scene


# --------------------------------------------------------------------------- bmesh parts
def new_bm() -> bmesh.types.BMesh:
    return bmesh.new()


def bm_box(bm, centre, size, matrix=None):
    """Add a box to `bm`. Returns the six new faces so a caller can bevel or inset them."""
    before = set(bm.faces)
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(centre) @ Matrix.Diagonal(Vector(size).to_4d()))
    if matrix is not None:
        bmesh.ops.transform(bm, matrix=matrix, verts=[v for v in bm.verts if v not in before and v.is_valid])
    return [f for f in bm.faces if f not in before]


def bm_cylinder(bm, centre, radius, depth, segments=16, axis="Z", cap=True):
    before = set(bm.faces)
    mat = Matrix.Translation(centre)
    if axis == "X":
        mat = mat @ Matrix.Rotation(math.radians(90), 4, "Y")
    elif axis == "Y":
        mat = mat @ Matrix.Rotation(math.radians(90), 4, "X")
    bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=segments,
                          radius1=radius, radius2=radius, depth=depth, matrix=mat)
    return [f for f in bm.faces if f not in before]


def bm_cone(bm, centre, radius1, radius2, depth, segments=16, axis="Z"):
    before = set(bm.faces)
    mat = Matrix.Translation(centre)
    if axis == "X":
        mat = mat @ Matrix.Rotation(math.radians(90), 4, "Y")
    elif axis == "Y":
        mat = mat @ Matrix.Rotation(math.radians(90), 4, "X")
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                          radius1=radius1, radius2=radius2, depth=depth, matrix=mat)
    return [f for f in bm.faces if f not in before]


def bm_uvsphere(bm, centre, radius, u=16, v=8):
    before = set(bm.faces)
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=radius,
                              matrix=Matrix.Translation(centre))
    return [f for f in bm.faces if f not in before]


def bm_lathe(bm, profile, segments=24, axis="Z", centre=(0, 0, 0)):
    """Spin a 2D profile (list of (radius, height)) into a solid of revolution.

    A lathe is the cheap way to make a post, a boss or a bowl: one profile, one spin, and
    every ring is already welded. Extruding a stack of cylinders gives z-fighting caps and
    three times the faces.
    """
    before = set(bm.verts)
    verts = [bm.verts.new((r, 0.0, z)) for r, z in profile]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1),
                   dvec=(0, 0, 0), angle=math.tau, steps=segments, use_merge=True)
    fresh = [v for v in bm.verts if v not in before and v.is_valid]
    bmesh.ops.remove_doubles(bm, verts=fresh or bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=[f for f in bm.faces if any(v in fresh for v in f.verts)] or bm.faces)
    # Move only what this call made: translating all of bm also drags geometry added earlier.
    fresh = [v for v in bm.verts if v not in before and v.is_valid]
    if axis != "Z":
        rot = Matrix.Rotation(math.radians(90), 4, "Y" if axis == "X" else "X")
        bmesh.ops.transform(bm, matrix=rot, verts=fresh)
    bmesh.ops.translate(bm, vec=Vector(centre), verts=fresh)
    return bm


def bm_loft(bm, rings, cap_start=True, cap_end=True):
    """Bridge a list of rings (each a list of Vector points, same length) into a skin.

    This is the blade and pick shape: a loft keeps the section count low and the silhouette
    exact, where a boolean of many boxes gives the same outline with ten times the faces.
    """
    made = []
    for ring in rings:
        made.append([bm.verts.new(p) for p in ring])
    for a, b in zip(made, made[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap_start:
        bm.faces.new(tuple(reversed(made[0])))
    if cap_end:
        bm.faces.new(tuple(made[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def bm_rope(bm, points, radius, sides=6, twist=0.0):
    """Sweep a small circle along a polyline: the cheap rope, cable or wire."""
    rings = []
    for i, p in enumerate(points):
        if i == 0:
            tangent = (points[1] - p)
        elif i == len(points) - 1:
            tangent = (p - points[-2])
        else:
            tangent = (points[i + 1] - points[i - 1])
        tangent.normalize()
        up = Vector((0, 0, 1))
        if abs(tangent.dot(up)) > 0.95:
            up = Vector((0, 1, 0))
        side = tangent.cross(up).normalized()
        up2 = side.cross(tangent).normalized()
        ring = []
        for s in range(sides):
            a = math.tau * s / sides + twist * i
            ring.append(p + side * (math.cos(a) * radius) + up2 * (math.sin(a) * radius))
        rings.append(ring)
    return bm_loft(bm, rings)


def bm_hex_plate(bm, centre, radius, thickness, normal="Z"):
    """A hex nut: six-sided disc, the cheapest readable fastener at arm's length."""
    return bm_cylinder(bm, centre, radius, thickness, segments=6, axis=normal)


# --------------------------------------------------------------------------- edits
def weld(bm, dist=1e-4):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=dist)


def recalc(bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)


def bevel(bm, width=0.01, segments=2, angle=30.0):
    """Bevel every hard edge in one bmesh call and shade smooth over it.

    Weighted normals then keep the flat faces flat, so the edge highlight reads without
    adding a support loop.
    """
    edges = [e for e in bm.edges if e.is_manifold and e.calc_face_angle(0.0) > math.radians(angle)]
    if edges:
        bmesh.ops.bevel(bm, geom=edges, offset=width, segments=segments, profile=0.5,
                        affect="EDGES", clamp_overlap=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)


def to_object(bm, name, material=None, smooth=True):
    mesh = bpy.data.meshes.new(name + "Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    if material is not None:
        mesh.materials.append(material)
    if smooth:
        for poly in mesh.polygons:
            poly.use_smooth = True
    return obj


def weighted_normals(obj, keep_sharp=30.0):
    """Smooth shading that still reads an edge: one modifier, applied at the end."""
    # Blender 4.5 has no Mesh.use_auto_smooth; smooth-by-angle is a modifier now, and the
    # Weighted Normal modifier is what keeps a bevel edge reading under smooth shading.
    mod = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    mod.keep_sharp = True
    mod.weight = 50
    mod.mode = "FACE_AREA"
    return mod


def triangulate(obj):
    mod = obj.modifiers.new("Triangulate", "TRIANGULATE")
    mod.quad_method = "BEAUTY"
    mod.keep_custom_normals = True
    return mod


def decimate_to(obj, target_faces: int):
    faces = len(obj.data.polygons)
    if faces <= target_faces:
        return None
    mod = obj.modifiers.new("LOD", "DECIMATE")
    mod.ratio = target_faces / float(faces)
    mod.use_collapse_triangulate = True
    return mod


def apply_all(obj):
    bpy.context.view_layer.objects.active = obj
    for mod in list(obj.modifiers):
        bpy.ops.object.modifier_apply(modifier=mod.name)


def join_objects(objs, name):
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    joined = bpy.context.object
    joined.name = name
    for poly in joined.data.polygons:
        poly.use_smooth = True
    return joined


# --------------------------------------------------------------------------- uv, colour
def uv_unwrap(obj, mode="smart", island_margin=0.02):
    """UVs inside 0-1 with real padding.

    `smart` is Smart UV Project with the angle limit raised, which is what a hard-surface
    prop wants: one island per flat plate. `box` and `cyl` are cheaper and are what a
    barrel, a post or a rope should use.
    """
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    if mode == "smart":
        bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=island_margin,
                                 correct_aspect=True, scale_to_bounds=True)
    elif mode == "box":
        bpy.ops.uv.cube_project(cube_size=1.0, correct_aspect=True, scale_to_bounds=True)
    else:
        bpy.ops.uv.cylinder_project(direction="ALIGN_TO_OBJECT", correct_aspect=True,
                                    scale_to_bounds=True)
    bpy.ops.object.mode_set(mode="OBJECT")
    return len(obj.data.uv_layers)


def vertex_colours(obj, bake="ao", name="Col"):
    """A colour attribute Roblox reads as a vertex colour.

    Roblox wants one colour per corner, so the attribute is set on the CORNER domain of the
    colour attribute, and the material multiplies base colour by it.
    """
    mesh = obj.data
    if name in mesh.color_attributes:
        mesh.color_attributes.remove(mesh.color_attributes[name])
    attr = mesh.color_attributes.new(name=name, type="BYTE_COLOR", domain="CORNER")
    for poly in mesh.polygons:
        for loop_index in poly.loop_indices:
            shade = 1.0
            if bake == "ao":
                up = poly.normal.z
                shade = 0.55 + 0.45 * max(0.0, up)
            attr.data[loop_index].color = (shade, shade, shade, 1.0)
    return attr


def add_material(obj, material, faces_from=None):
    """Multi-material join: one mesh, one material slot per look."""
    if material.name in [m.name for m in obj.data.materials if m]:
        return [m.name for m in obj.data.materials].index(material.name)
    obj.data.materials.append(material)
    return len(obj.data.materials) - 1


def assign_faces(obj, slot, predicate):
    for poly in obj.data.polygons:
        if predicate(poly):
            poly.material_index = slot


# --------------------------------------------------------------------------- export
def export_glb(obj, path, with_textures=True):
    # Tangents (needed by a normal map) only exist on tris and quads, so an ngon cap makes the
    # export abort. Triangulate here, once, right before the write.
    if any(len(p.vertices) > 4 for p in obj.data.polygons):
        mod = obj.modifiers.new("ExportTriangulate", "TRIANGULATE")
        mod.quad_method = "BEAUTY"
        mod.keep_custom_normals = True
        apply_all(obj)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for o in bpy.context.scene.objects:
        o.select_set(o is obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
        export_yup=True,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        # JPEG keeps a noisy 1024 map near 200 KB instead of 4 MB, and Roblox reads it.
        export_image_format="JPEG" if with_textures else "NONE",
        export_vertex_color="ACTIVE" if obj.data.color_attributes else "NONE",
        export_tangents=True,
        export_extras=True,
    )
    return os.path.getsize(path)


def triangle_count(obj) -> int:
    mesh = obj.data
    return sum(max(1, len(p.vertices) - 2) for p in mesh.polygons)


# --------------------------------------------------------------------------- render
STUDIO_LOOKS = {
    "three_quarter": (Vector((3.4, -4.6, 2.9)), "EEVEE"),
    "front": (Vector((0.0, -6.2, 1.4)), "EEVEE"),
    "side": (Vector((6.2, 0.0, 1.4)), "EEVEE"),
    "back": (Vector((0.0, 6.2, 1.4)), "EEVEE"),
    "close": (Vector((1.5, -2.1, 1.9)), "CYCLES"),
}


def studio(focus=(0, 0, 1.2), size=4.0):
    """A neutral three-light product stage, so every asset is judged under the same light.

    EEVEE at 512 for the five standard views and Cycles for the close-up: the close-up is the
    one that has to show a chip, a bevel or a grain, and Cycles shows it without a light rig
    guess.
    """
    scene = bpy.context.scene
    scene.render.film_transparent = False
    world = bpy.data.worlds.new("Studio") if not bpy.data.worlds else bpy.data.worlds[0]
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        # A metal with no bright environment bakes and renders black, so the studio keeps a
        # light grey sky behind the key/fill/rim.
        bg.inputs[0].default_value = (0.30, 0.32, 0.36, 1.0)
        bg.inputs[1].default_value = 1.4
    for name, loc, energy, size_m in (
        ("Key", (4.0, -5.0, 6.0), 900, 3.0),
        ("Fill", (-5.0, -2.0, 2.5), 260, 4.0),
        ("Rim", (0.0, 6.0, 4.0), 500, 3.0),
    ):
        light_data = bpy.data.lights.new(name, "AREA")
        light_data.energy = energy
        light_data.size = size_m
        light = bpy.data.objects.new(name, light_data)
        light.location = loc
        light.rotation_euler = (Vector(focus) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        bpy.context.collection.objects.link(light)
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = 62
    cam = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam)
    scene.camera = cam
    return cam


def shoot(cam, path, look="three_quarter", focus=(0, 0, 1.2), res=512, samples=24, engine=None,
          scale=1.0):
    scene = bpy.context.scene
    offset, default_engine = STUDIO_LOOKS[look]
    cam.location = Vector(focus) + offset * scale
    cam.rotation_euler = (Vector(focus) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.resolution_x = res
    scene.render.resolution_y = res
    scene.render.filepath = path
    engine = engine or default_engine
    scene.render.engine = "CYCLES" if engine == "CYCLES" else "BLENDER_EEVEE_NEXT"
    if scene.render.engine == "CYCLES":
        scene.cycles.samples = samples
        scene.cycles.device = "CPU"
        scene.cycles.use_denoising = True
    else:
        scene.eevee.taa_render_samples = max(16, samples)
        scene.eevee.use_raytracing = True
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    return path


def views(cam, folder, stem, focus=(0, 0, 1.2), res=512, size=4.0, close_at=None):
    """Five views at a distance that fits the asset; the close-up frames its top third."""
    out = []
    scale = max(0.2, size / 4.0)
    for look in ("front", "side", "back", "three_quarter", "close"):
        point = close_at if (look == "close" and close_at is not None) else focus
        out.append(shoot(cam, os.path.join(folder, f"{stem}-{look}.png"), look=look,
                         focus=point, res=res if look != "close" else max(res, 768),
                         scale=scale if look != "close" else scale * 0.55))
    return out


def finish_asset(obj, folder, stem, camera, focus=(0, 0, 1.2), lods=True, res=512, blend=True,
                 budget=None):
    """LOD checks, GLB, five views and the .blend: one ending for every asset builder.

    `budget` is the triangle count stated before modelling (docs/blender-standard.md). It is
    checked here so an over-budget asset is named at build time, not after a review.
    """
    tris = triangle_count(obj)
    if budget is not None and tris > budget:
        print(f"[budget] {stem}: OVER by {tris - budget} tris ({tris} of {budget}); "
              f"decimating to the budget", flush=True)
        mod = obj.modifiers.new("Budget", "DECIMATE")
        mod.ratio = budget / float(tris)
        mod.use_collapse_triangulate = True
        apply_all(obj)
        tris = triangle_count(obj)
        print(f"[budget] {stem}: now {tris} tris", flush=True)
    elif budget is not None:
        print(f"[budget] {stem}: {tris} of {budget} tris, {budget - tris} spare", flush=True)
    lod_tris = []
    if lods:
        for ratio in (0.5, 0.25):
            copy = obj.copy()
            copy.data = obj.data.copy()
            bpy.context.collection.objects.link(copy)
            mod = copy.modifiers.new("LOD", "DECIMATE")
            mod.ratio = ratio
            mod.use_collapse_triangulate = True
            apply_all(copy)
            lod_tris.append(triangle_count(copy))
            bpy.data.objects.remove(copy, do_unlink=True)
    glb = os.path.join(folder, stem + ".glb")
    size_bytes = export_glb(obj, glb)
    dims = obj.dimensions
    height = dims.z or 1.0
    close_at = (focus[0], focus[1], focus[2] + height * 0.34)
    shots = views(camera, folder, stem, focus=focus, res=res,
                  size=max(dims.x, dims.y, height), close_at=close_at)
    if blend:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, stem + ".blend"))
    return {"stem": stem, "tris": tris, "budget": budget, "over": max(0, tris - (budget or tris)),
            "lod50": lod_tris[0] if lod_tris else tris,
            "lod25": lod_tris[-1] if lod_tris else tris, "glb_bytes": size_bytes,
            "glb": os.path.relpath(glb, ROOT),
            "views": [os.path.relpath(p, ROOT) for p in shots]}


def write_report(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
    return path
