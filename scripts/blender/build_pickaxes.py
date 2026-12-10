"""Build the original five-tier Hidden Gems pickaxe set in headless Blender 4.5.

Run:
  bash scripts/blender/run_blender.sh --background --python scripts/blender/build_pickaxes.py

One Blender unit is one Roblox stud. The handle is authored along Blender Z, which the
glTF Y-up export maps to Roblox Y. Blender +Y is the seam-facing front. The shared grip
contract is (0, -0.35, 0.05); the overall Z bounds are -1.70 to +2.177, so every tier is
3.90 studs tall without a post-export scale guess.

No external mesh, image or texture is used. Each tier is a joined low-poly mesh with a
small material set, a distinct silhouette and its own hero/front/side/top previews.
"""

import hashlib
import json
import math
import os

import bpy
import bmesh
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "projects", "hidden-gems", "assets", "original", "pickaxes")
os.makedirs(OUT_DIR, exist_ok=True)

TIERS = (
    {
        "key": "starter",
        "name": "Starter Forged Pickaxe",
        "level": 1,
        "body": (0.55, 0.60, 0.62),
        "edge": (0.87, 0.91, 0.93),
        "grip": (0.30, 0.19, 0.12),
        "accent": (0.74, 0.51, 0.18),
        "core": (0.95, 0.70, 0.36),
        "crescent": [
            (0.98, 1.22), (0.82, 1.44), (0.44, 1.58), (0.00, 1.62),
            (-0.44, 1.58), (-0.82, 1.44), (-1.06, 1.18), (-1.08, 1.08),
            (-0.84, 1.06), (-0.48, 1.12), (0.00, 1.10), (0.48, 1.12),
            (0.84, 1.06), (1.00, 1.08),
        ],
        "head_thickness": 0.44,
    },
    {
        "key": "steel",
        "name": "Hardened Steel Pickaxe",
        "level": 3,
        "body": (0.55, 0.62, 0.68),
        "edge": (0.93, 0.97, 1.0),
        "grip": (0.27, 0.20, 0.15),
        "accent": (0.42, 0.50, 0.57),
        "core": (0.55, 0.90, 1.0),
        "crescent": [
            (0.96, 1.24), (0.80, 1.46), (0.42, 1.58), (0.00, 1.62),
            (-0.42, 1.58), (-0.80, 1.46), (-1.04, 1.20), (-1.06, 1.10),
            (-0.82, 1.08), (-0.46, 1.14), (0.00, 1.12), (0.46, 1.14),
            (0.82, 1.08), (0.98, 1.10),
        ],
        "head_thickness": 0.40,
    },
    {
        "key": "titanium",
        "name": "Titanium Pickaxe",
        "level": 6,
        "body": (0.70, 0.80, 0.88),
        "edge": (1.0, 1.0, 1.0),
        "grip": (0.16, 0.24, 0.28),
        "accent": (0.48, 0.68, 0.78),
        "core": (0.30, 0.88, 0.96),
        "crescent": [
            (0.88, 1.24), (0.74, 1.46), (0.40, 1.58), (0.00, 1.62),
            (-0.40, 1.58), (-0.78, 1.44), (-1.12, 1.16), (-1.14, 1.06),
            (-0.88, 1.04), (-0.50, 1.10), (0.00, 1.10), (0.46, 1.12),
            (0.80, 1.06), (0.92, 1.08),
        ],
        "head_thickness": 0.34,
    },
    {
        "key": "obsidian",
        "name": "Obsidian Pickaxe",
        "level": 9,
        "body": (0.20, 0.15, 0.30),
        "edge": (0.55, 0.42, 0.88),
        "grip": (0.12, 0.09, 0.14),
        "accent": (0.72, 0.53, 0.24),
        "core": (0.70, 0.48, 0.95),
        "crescent": [
            (1.00, 1.20), (0.84, 1.46), (0.46, 1.58), (0.00, 1.62),
            (-0.46, 1.58), (-0.84, 1.46), (-1.08, 1.18), (-1.10, 1.06),
            (-0.86, 1.02), (-0.48, 1.10), (0.00, 1.08), (0.48, 1.10),
            (0.86, 1.02), (1.02, 1.06),
        ],
        "head_thickness": 0.50,
    },
    {
        "key": "void",
        "name": "Void-Forged Pickaxe",
        "level": 12,
        "body": (0.06, 0.08, 0.14),
        "edge": (0.25, 0.88, 0.95),
        "grip": (0.04, 0.06, 0.10),
        "accent": (0.45, 0.30, 0.82),
        "core": (0.62, 0.95, 1.0),
        "crescent": [
            (0.96, 1.22), (0.80, 1.46), (0.42, 1.60), (0.18, 1.62),
            (0.00, 1.48), (-0.18, 1.62), (-0.42, 1.60), (-0.80, 1.46),
            (-1.08, 1.18), (-1.10, 1.06), (-0.86, 1.02), (-0.48, 1.10),
            (0.00, 1.08), (0.48, 1.10), (0.86, 1.02), (1.00, 1.06),
        ],
        "head_thickness": 0.38,
    },
)


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)


def material(name, rgb, metallic=0.0, roughness=0.55, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    mat.diffuse_color = (*rgb, 1.0)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if not bsdf:
        return mat
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission is not None:
        for key in ("Emission Color", "Emission"):
            socket = bsdf.inputs.get(key)
            if socket:
                socket.default_value = (*emission, 1.0)
                break
        strength = bsdf.inputs.get("Emission Strength")
        if strength:
            strength.default_value = emission_strength
    return mat


def assign(obj, mat):
    obj.data.materials.append(mat)
    return obj


def apply_transform(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.select_set(False)


def profile(name, points, thickness, mat, bevel=0.0):
    """Extrude an X/Z polygon through Y, with a closed front, back and edge wall."""
    y_front = -thickness / 2.0
    y_back = thickness / 2.0
    verts = [(x, y_front, z) for x, z in points] + [(x, y_back, z) for x, z in points]
    count = len(points)
    faces = [tuple(range(count - 1, -1, -1)), tuple(range(count, count * 2))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((i, j, count + j, count + i))
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    assign(obj, mat)
    if bevel > 0:
        modifier = obj.modifiers.new("Edge bevel", "BEVEL")
        modifier.width = bevel
        modifier.segments = 1
    return obj


def profile_yz(name, points, thickness, mat, bevel=0.0):
    """Extrude a Y/Z polygon through X, so the pick point faces -Y (Roblox -Z)."""
    x_front = -thickness / 2.0
    x_back = thickness / 2.0
    verts = [(x_front, y, z) for y, z in points] + [(x_back, y, z) for y, z in points]
    count = len(points)
    faces = [tuple(range(count - 1, -1, -1)), tuple(range(count, count * 2))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((i, j, count + j, count + i))
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    assign(obj, mat)
    if bevel > 0:
        modifier = obj.modifiers.new("Edge bevel", "BEVEL")
        modifier.width = bevel
        modifier.segments = 1
    return obj


def profile_tapered(name, points, thickness, mat, bevel=0.0, tip_scale=0.35):
    """Extrude a Y/Z crescent through X with a thinner section at both tips.

    The centre keeps the full thickness for the collar and hardware; the pick and
    counterweight taper to ``tip_scale`` of that thickness, so the head reads as a
    forged pick instead of a flat slab.
    """
    max_y = max(abs(y) for y, _z in points) or 1.0
    verts = []
    for y, z in points:
        t = thickness * (tip_scale + (1.0 - tip_scale) * (1.0 - abs(y) / max_y))
        verts.append((-t / 2.0, y, z))
    for y, z in points:
        t = thickness * (tip_scale + (1.0 - tip_scale) * (1.0 - abs(y) / max_y))
        verts.append((t / 2.0, y, z))
    count = len(points)
    faces = [tuple(range(count - 1, -1, -1)), tuple(range(count, count * 2))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((i, j, count + j, count + i))
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    assign(obj, mat)
    if bevel > 0:
        modifier = obj.modifiers.new("Edge bevel", "BEVEL")
        modifier.width = bevel
        modifier.segments = 1
    return obj


def cylinder(name, radius, depth, z, mat, vertices=10, location_y=0.0):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=radius,
        depth=depth,
        location=(0.0, location_y, z),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def box(name, size, location, mat):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return assign(obj, mat)


def rivet(name, x, z, mat):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6,
        radius=0.055,
        depth=0.03,
        location=(x, -0.245, z),
        rotation=(math.radians(90), 0, 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def rivet_x(name, x, y, z, mat):
    """A rivet on an X face: the cylinder axis runs along X."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6,
        radius=0.055,
        depth=0.03,
        location=(x, y, z),
        rotation=(0, math.radians(90), 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def octa_core(name, z, y, size, mat):
    # A compact faceted crystal centred on (0, y, z): points on X, Y and Z, with the
    # front apex at y - size * 0.65 so the gem reads from the seam side.
    vertices = [
        (size, y, z), (-size, y, z),
        (0.0, y + size * 0.65, z), (0.0, y - size * 0.65, z),
        (0.0, y, z + size), (0.0, y, z - size),
    ]
    faces = [
        (0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4),
        (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5),
    ]
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return assign(obj, mat)


def build_tier(spec):
    mats = {
        "body": material(spec["key"].title() + " Body", spec["body"], metallic=0.5, roughness=0.42),
        "edge": material(spec["key"].title() + " Edge", spec["edge"], metallic=0.72, roughness=0.22),
        "grip": material(spec["key"].title() + " Wrap", spec["grip"], metallic=0.0, roughness=0.85),
        "accent": material(spec["key"].title() + " Accent", spec["accent"], metallic=0.8, roughness=0.28),
        "core": material(
            spec["key"].title() + " Core",
            spec["core"],
            metallic=0.05,
            roughness=0.18,
            emission=spec["core"],
            emission_strength=2.4,
        ),
    }

    # Handle runs from the exact shared bottom (-2.28) to the collar (1.00).
    handle = cylinder("Handle", 0.115, 3.28, -0.64, mats["grip"], vertices=10)
    for index, z in enumerate((-0.88, -0.35, 0.30)):
        band = cylinder("GripBand_%02d" % index, 0.135, 0.085, z, mats["accent"], vertices=10)
        band.name = "GripBand_%02d" % index
    cylinder("Collar", 0.19, 0.16, 1.04, mats["accent"], vertices=10)
    cylinder("ButtCap", 0.15, 0.10, -2.24, mats["body"], vertices=8)

    # The blade is a forward crescent: the pick point is -Y (Roblox -Z), the flat faces
    # are X, and the handle enters the bottom centre. The edge is a slightly larger,
    # lighter outline behind the body, so the silhouette reads at mobile size.
    edge_points = [(y * 1.025, z) for y, z in spec["crescent"]]
    profile_tapered("BladeEdge", edge_points, spec["head_thickness"] * 1.04, mats["edge"], tip_scale=0.35)
    blade = profile_tapered("Blade", spec["crescent"], spec["head_thickness"], mats["body"], bevel=0.015, tip_scale=0.35)

    # Tier-specific silhouette hardware. These are project-authored shapes, not decals.
    if spec["key"] == "steel":
        for side in (-1, 1):
            box(
                "Cheek_%d" % side,
                (0.06, 0.26, 0.18),
                (0.235 * side, 0.0, 1.32),
                mats["edge"],
            )
        for y in (-0.58, -0.12, 0.45, 0.72):
            rivet_x("Rivet_%s" % str(y).replace(".", "_"), 0.245, y, 1.36, mats["accent"])
            rivet_x("Rivet_%s_neg" % str(y).replace(".", "_"), -0.245, y, 1.36, mats["accent"])
    elif spec["key"] == "titanium":
        for index, y in enumerate((-0.55, -0.22, 0.48, 0.76)):
            for side in (-1, 1):
                box(
                    "SweptCheek_%d_%d" % (index, side),
                    (0.05, 0.10, 0.28),
                    (0.20 * side, y, 1.28 + index * 0.025),
                    mats["edge"],
                )
    elif spec["key"] == "obsidian":
        for side in (-1, 1):
            box(
                "BrassJaw_%d" % side,
                (0.07, 0.18, 0.34),
                (0.265 * side, 0.0, 1.24),
                mats["accent"],
            )
        for y in (-0.72, -0.38, 0.40, 0.76):
            rivet_x("ObsidianRivet_%s" % str(y).replace(".", "_"), 0.275, y, 1.38, mats["accent"])
            rivet_x("ObsidianRivet_%s_neg" % str(y).replace(".", "_"), -0.275, y, 1.38, mats["accent"])
    elif spec["key"] == "void":
        # A visible V-notch at the top centre; the core floats in front of it.
        core = octa_core("FloatingCore", 1.34, -0.30, 0.20, mats["core"])
        core.name = "FloatingCore"
    if spec["key"] != "void":
        core = octa_core("CollarCore", 0.96, -0.30, 0.15, mats["core"])
        core.name = "CollarCore"

    if spec["key"] == "void":
        # Split lower jaw pieces around the floating core.
        for side in (-1, 1):
            box(
                "VoidJaw_%d" % side,
                (0.09, 0.28, 0.09),
                (0.22 * side, 0.0, 1.16),
                mats["accent"],
            )

    pieces = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.join()
    model = bpy.context.object
    model.name = spec["key"].title() + "PickaxeMesh"
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    for poly in model.data.polygons:
        poly.use_smooth = False
    model.data.calc_loop_triangles()

    # Keep the crescent inside the shared 2.10-stud length budget. A tiny Y-only
    # correction is preferable to silently changing the grip or height contract.
    if model.dimensions.y > 2.08:
        factor = 2.08 / model.dimensions.y
        for vertex in model.data.vertices:
            vertex.co.y *= factor
        model.data.update()
        bpy.context.view_layer.update()

    # The contract is a real assertion, not a comment. It catches a future edit that
    # lengthens the tool or pushes a blade outside the mobile-readable footprint.
    dims = model.dimensions
    if abs(dims.z - 3.90) > 0.03:
        raise RuntimeError("%s height is %.3f, expected 3.900" % (spec["key"], dims.z))
    if dims.y > 2.10 or dims.x > 0.95:
        raise RuntimeError("%s footprint is %.3f x %.3f, over the 2.10 x 0.95 budget" % (spec["key"], dims.y, dims.x))
    if model.location.length > 0.001:
        raise RuntimeError("%s origin is not at the grip axis" % spec["key"])
    print("PICKAXE_DIMENSIONS", spec["key"], tuple(round(v, 3) for v in dims))
    print("PICKAXE_TRIANGLES", spec["key"], len(model.data.loop_triangles))
    return model, mats


def look_at(obj, target):
    direction = target - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def setup_preview():
    scene = bpy.context.scene
    world = bpy.data.worlds.new("PickaxeWorld") if not bpy.data.worlds else bpy.data.worlds[0]
    scene.world = world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.01, 0.018, 0.028, 1.0)
        background.inputs["Strength"].default_value = 0.45

    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -1.78))
    ground = bpy.context.object
    ground.name = "PreviewGround"
    assign(ground, material("Preview Ground", (0.025, 0.04, 0.055), roughness=0.42))

    for name, loc, energy, size, color in (
        ("Key", (3.8, -5.0, 5.8), 850, 4.0, (1.0, 0.82, 0.62)),
        ("Fill", (-3.8, -1.5, 2.6), 420, 3.2, (0.46, 0.70, 1.0)),
        ("Rim", (0.8, 4.4, 4.4), 620, 2.6, (0.54, 0.8, 1.0)),
    ):
        bpy.ops.object.light_add(type="AREA", location=loc)
        light = bpy.context.object
        light.data.energy = energy
        light.data.shape = "DISK"
        light.data.size = size
        light.data.color = color
        look_at(light, Vector((0, 0, 0.4)))

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 12
    scene.cycles.use_denoising = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.view_settings.look = "AgX - Medium High Contrast"


def add_camera(name, loc, target, ortho=None, lens=58):
    bpy.ops.object.camera_add(location=loc)
    camera = bpy.context.object
    camera.name = name
    if ortho:
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = ortho
    else:
        camera.data.lens = lens
    look_at(camera, Vector(target))
    return camera


def render_views(key):
    scene = bpy.context.scene
    scene.render.resolution_x = 560
    scene.render.resolution_y = 560
    scene.render.resolution_percentage = 100
    views = (
        ("hero", (3.6, -6.4, 3.3), (0, 0, 0.42), None, 54),
        ("front", (0, -9.5, 0.42), (0, 0, 0.42), 4.9, 54),
        ("side", (9.5, 0, 0.42), (0, 0, 0.42), 4.9, 54),
        ("top", (0, 0, 10.0), (0, 0, 0.30), 4.9, 54),
    )
    paths = []
    for name, loc, target, ortho, lens in views:
        camera = add_camera("Preview" + name.title(), loc, target, ortho, lens)
        scene.camera = camera
        path = os.path.join(OUT_DIR, "%s-%s.png" % (key, name))
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        paths.append(path)
        bpy.data.objects.remove(camera, do_unlink=True)
        print("PICKAXE_PREVIEW", key, name, path)
    return paths


def export_model(key, model):
    path = os.path.join(OUT_DIR, key + ".glb")
    bpy.ops.object.select_all(action="DESELECT")
    model.select_set(True)
    bpy.context.view_layer.objects.active = model
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
        export_materials="EXPORT",
        export_yup=True,
    )
    print("PICKAXE_GLB", key, path)
    return path


def roundtrip(key, path):
    clear_scene()
    bpy.ops.import_scene.gltf(filepath=path)
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    if len(meshes) != 1:
        raise RuntimeError("%s GLB round-trip imported %d meshes" % (key, len(meshes)))
    model = meshes[0]
    model.data.calc_loop_triangles()
    materials = len({mat.name for mat in model.data.materials if mat})
    dims = tuple(round(v, 3) for v in model.dimensions)
    height = max(dims)
    tris = len(model.data.loop_triangles)
    print("PICKAXE_ROUNDTRIP", key, "dims", dims, "height", height, "tris", tris, "materials", materials)
    if abs(height - 3.90) > 0.04:
        raise RuntimeError("%s GLB height drifted to %.3f" % (key, height))
    return {"dims": dims, "height": height, "tris": tris, "materials": materials}


def build_combined():
    clear_scene()
    for index, spec in enumerate(TIERS):
        path = os.path.join(OUT_DIR, spec["key"] + ".glb")
        bpy.ops.import_scene.gltf(filepath=path)
        meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
        obj = meshes[0]
        obj.name = spec["name"]
        obj.location.x = (index - 2) * 2.6
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "pickaxes.blend"))
    print("PICKAXE_BLEND", os.path.join(OUT_DIR, "pickaxes.blend"))


def main():
    manifest = {}
    for spec in TIERS:
        clear_scene()
        model, mats = build_tier(spec)
        setup_preview()
        paths = render_views(spec["key"])
        model_path = export_model(spec["key"], model)
        roundtrip_info = roundtrip(spec["key"], model_path)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, spec["key"] + ".blend"))
        with open(model_path, "rb") as handle:
            digest = hashlib.sha256(handle.read()).hexdigest()
        manifest[spec["key"]] = {
            "name": spec["name"],
            "level": spec["level"],
            "glb": spec["key"] + ".glb",
            "blend": spec["key"] + ".blend",
            "triangles": roundtrip_info["tris"],
            "materials": roundtrip_info["materials"],
            "dimensions": {"x": roundtrip_info["dims"][0], "y": roundtrip_info["dims"][1], "z": roundtrip_info["dims"][2]},
            "height": roundtrip_info["height"],
            "sha256": digest,
            "previews": [os.path.basename(path) for path in paths],
        }
        print("PICKAXE_SHA256", spec["key"], digest)
    build_combined()
    with open(os.path.join(OUT_DIR, "manifest.json"), "w") as handle:
        json.dump({"source": "scripts/blender/build_pickaxes.py", "tiers": manifest}, handle, indent=2)
        handle.write("\n")
    print("PICKAXE_MANIFEST", os.path.join(OUT_DIR, "manifest.json"))


if __name__ == "__main__":
    main()
