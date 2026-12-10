"""Build the original five-tier Hidden Gems pickaxe set in headless Blender 4.5.

Run:
  bash scripts/blender/run_blender.sh --background --python scripts/blender/build_pickaxes.py

One Blender unit is one Roblox stud. The handle is authored along Blender Z, which the
glTF Y-up export maps to Roblox Y. Blender -Y is the seam-facing pick point, so it
becomes Roblox -Z. The shared grip contract is (0, -0.35, 0.05); the overall Z bounds
are -2.28 to +1.62, so every tier is exactly 3.90 studs tall without a post-export
scale guess.

From v61 the head is a lofted forged pick, not an extruded blob: a long tapered point
on -Y, a short flat adze on +Y, a socket collar, a leather-wrapped grip, raised wrap
bands and a glowing crystal core in the collar. Each tier changes the loft curve, the
thickness and its own hardware, so the five silhouettes differ at 28 studs.

No external mesh, image or texture is used. Each tier exports one joined low-poly mesh
with a small material set and its own hero/front/side/top previews.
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

TOP_Z = 1.62
BOTTOM_Z = -2.28
LENGTH = TOP_Z - BOTTOM_Z

# Section = (y, z_centre, half_height_z, half_width_x). The first section of each arm
# sits inside the socket; the last one is the cutting end.
TIERS = (
    {
        "key": "starter",
        "name": "Starter Forged Pickaxe",
        "level": 1,
        "body": (0.55, 0.58, 0.60),
        "edge": (0.88, 0.92, 0.94),
        "grip": (0.31, 0.20, 0.13),
        "accent": (0.76, 0.52, 0.18),
        "core": (0.96, 0.70, 0.36),
        "wrap": (0.24, 0.15, 0.10),
        # Compact hand-forged iron: short, thick, blunt adze.
        "pick": [
            (0.00, 1.36, 0.26, 0.130),
            (-0.28, 1.37, 0.20, 0.110),
            (-0.56, 1.32, 0.145, 0.090),
            (-0.86, 1.26, 0.075, 0.055),
            (-1.12, 1.20, 0.022, 0.026),
        ],
        "adze": [
            (0.00, 1.36, 0.26, 0.130),
            (0.20, 1.33, 0.21, 0.105),
            (0.36, 1.28, 0.195, 0.086),
            (0.44, 1.22, 0.185, 0.070),
        ],
        "core_size": 0.20,
        "core_y": -0.24,
    },
    {
        "key": "steel",
        "name": "Hardened Steel Pickaxe",
        "level": 3,
        "body": (0.56, 0.63, 0.69),
        "edge": (0.94, 0.97, 1.00),
        "grip": (0.27, 0.20, 0.15),
        "accent": (0.46, 0.55, 0.62),
        "core": (0.55, 0.90, 1.00),
        "wrap": (0.20, 0.16, 0.13),
        # Narrower and longer than the starter, with two riveted cheek plates.
        "pick": [
            (0.00, 1.36, 0.25, 0.100),
            (-0.32, 1.38, 0.185, 0.088),
            (-0.64, 1.33, 0.130, 0.072),
            (-0.96, 1.26, 0.068, 0.046),
            (-1.20, 1.19, 0.020, 0.022),
        ],
        "adze": [
            (0.00, 1.36, 0.25, 0.100),
            (0.22, 1.33, 0.20, 0.086),
            (0.40, 1.27, 0.185, 0.070),
            (0.48, 1.21, 0.170, 0.055),
        ],
        "core_size": 0.19,
        "core_y": -0.22,
    },
    {
        "key": "titanium",
        "name": "Titanium Pickaxe",
        "level": 6,
        "body": (0.72, 0.81, 0.89),
        "edge": (1.00, 1.00, 1.00),
        "grip": (0.16, 0.25, 0.29),
        "accent": (0.50, 0.70, 0.80),
        "core": (0.30, 0.88, 0.96),
        "wrap": (0.12, 0.19, 0.22),
        # Longest, thinnest sweep: the precision tool.
        "pick": [
            (0.00, 1.36, 0.23, 0.082),
            (-0.36, 1.40, 0.165, 0.070),
            (-0.72, 1.36, 0.115, 0.058),
            (-1.08, 1.28, 0.056, 0.036),
            (-1.28, 1.20, 0.018, 0.020),
        ],
        "adze": [
            (0.00, 1.36, 0.23, 0.082),
            (0.22, 1.34, 0.185, 0.070),
            (0.42, 1.28, 0.170, 0.055),
            (0.50, 1.21, 0.155, 0.042),
        ],
        "core_size": 0.17,
        "core_y": -0.19,
    },
    {
        "key": "obsidian",
        "name": "Obsidian Pickaxe",
        "level": 9,
        "body": (0.21, 0.16, 0.31),
        "edge": (0.55, 0.43, 0.89),
        "grip": (0.13, 0.10, 0.15),
        "accent": (0.74, 0.55, 0.25),
        "core": (0.71, 0.49, 0.96),
        "wrap": (0.11, 0.08, 0.13),
        # Broad, heavy volcanic glass with brass jaws.
        "pick": [
            (0.00, 1.36, 0.26, 0.150),
            (-0.26, 1.36, 0.235, 0.135),
            (-0.52, 1.31, 0.175, 0.110),
            (-0.82, 1.24, 0.095, 0.068),
            (-1.08, 1.17, 0.028, 0.030),
        ],
        "adze": [
            (0.00, 1.36, 0.26, 0.150),
            (0.20, 1.33, 0.230, 0.125),
            (0.38, 1.26, 0.215, 0.100),
            (0.46, 1.20, 0.200, 0.082),
        ],
        "core_size": 0.23,
        "core_y": -0.27,
    },
    {
        "key": "void",
        "name": "Void-Forged Pickaxe",
        "level": 12,
        "body": (0.06, 0.08, 0.14),
        "edge": (0.25, 0.88, 0.95),
        "grip": (0.05, 0.07, 0.11),
        "accent": (0.46, 0.31, 0.83),
        "core": (0.62, 0.95, 1.00),
        "wrap": (0.04, 0.05, 0.09),
        # Asymmetric endgame: longest pick, split crown, floating core.
        "pick": [
            (0.00, 1.36, 0.24, 0.105),
            (-0.34, 1.40, 0.175, 0.092),
            (-0.70, 1.35, 0.120, 0.072),
            (-1.06, 1.27, 0.054, 0.044),
            (-1.26, 1.19, 0.016, 0.018),
        ],
        "adze": [
            (0.00, 1.36, 0.24, 0.105),
            (0.24, 1.34, 0.200, 0.092),
            (0.44, 1.27, 0.185, 0.072),
            (0.54, 1.20, 0.170, 0.055),
        ],
        "core_size": 0.22,
        "core_y": -0.30,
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


def mesh_object(name, verts, faces, mat):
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
    return assign(obj, mat)


def loft_arm(name, sections, mat, bevel=0.012):
    """Loft a tapered four-vertex section along a spine.

    Every section is a rectangle in the X/Z plane at a given Y. The first ring is the
    socket (inside the collar), the last ring is the cutting end, so the arm narrows
    from a thick forged root to a thin point instead of reading as a slab.
    """
    verts = []
    for y, z, half_height, half_width in sections:
        verts.append((-half_width, y, z - half_height))
        verts.append((half_width, y, z - half_height))
        verts.append((half_width, y, z + half_height))
        verts.append((-half_width, y, z + half_height))
    faces = [(0, 3, 2, 1)]
    last = (len(sections) - 1) * 4
    faces.append((last, last + 1, last + 2, last + 3))
    for index in range(len(sections) - 1):
        a = index * 4
        b = a + 4
        for corner in range(4):
            nxt = (corner + 1) % 4
            faces.append((a + corner, b + corner, b + nxt, a + nxt))
    obj = mesh_object(name, verts, faces, mat)
    if bevel > 0:
        modifier = obj.modifiers.new("Edge bevel", "BEVEL")
        modifier.width = bevel
        modifier.segments = 2
        modifier.limit_method = "ANGLE"
    return obj


def cylinder(name, radius, depth, z, mat, vertices=14, location_y=0.0):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=radius,
        depth=depth,
        location=(0.0, location_y, z),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def cone(name, radius, depth, z, mat, vertices=12):
    bpy.ops.mesh.primitive_cone_add(
        vertices=vertices,
        radius1=radius,
        radius2=radius * 0.62,
        depth=depth,
        location=(0.0, 0.0, z),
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


def rivet_x(name, x, y, z, mat):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6,
        radius=0.05,
        depth=0.03,
        location=(x, y, z),
        rotation=(0, math.radians(90), 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def octa_core(name, z, y, size, mat):
    """A compact faceted crystal centred on (0, y, z), apexes on X, Y and Z."""
    vertices = [
        (size, y, z), (-size, y, z),
        (0.0, y + size * 0.65, z), (0.0, y - size * 0.65, z),
        (0.0, y, z + size), (0.0, y, z - size),
    ]
    faces = [
        (0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4),
        (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5),
    ]
    return mesh_object(name, vertices, faces, mat)


def build_grip(mats):
    """Shaft, leather wrap sleeve, raised wrap bands and the butt cap."""
    cylinder("Handle", 0.108, 3.28, -0.64, mats["body"], vertices=14)
    # A leather sleeve over the hand zone, so the grip reads as wrapped, not painted.
    cylinder("GripWrap", 0.124, 1.46, -0.80, mats["grip"], vertices=14)
    # Thin, closely spaced bands read as a hand-wrapped cord instead of a ribbed hose.
    for index in range(13):
        z = -0.24 - index * 0.105
        band = cylinder("Wrap_%02d" % index, 0.131, 0.026, z, mats["wrap"], vertices=14)
        band.name = "Wrap_%02d" % index
        # A few degrees of twist per band sells the spiral of a hand wrap.
        band.rotation_euler[2] = math.radians(index * 5.0)
    # Two narrow leather collars at the top and bottom of the wrap.
    cylinder("WrapTop", 0.150, 0.07, -0.10, mats["accent"], vertices=14)
    cylinder("WrapBottom", 0.150, 0.07, -1.56, mats["accent"], vertices=14)
    cone("ButtCap", 0.148, 0.16, -2.20, mats["body"])
    cylinder("ButtRing", 0.152, 0.05, -2.10, mats["accent"], vertices=14)


def build_tier(spec):
    mats = {
        "body": material(spec["key"].title() + " Body", spec["body"], metallic=0.55, roughness=0.40),
        "edge": material(spec["key"].title() + " Edge", spec["edge"], metallic=0.75, roughness=0.18),
        "grip": material(spec["key"].title() + " Leather", spec["grip"], metallic=0.0, roughness=0.86),
        "wrap": material(spec["key"].title() + " Wrap", spec["wrap"], metallic=0.0, roughness=0.92),
        "accent": material(spec["key"].title() + " Accent", spec["accent"], metallic=0.82, roughness=0.26),
        "core": material(
            spec["key"].title() + " Core",
            spec["core"],
            metallic=0.05,
            roughness=0.15,
            emission=spec["core"],
            emission_strength=0.7,
        ),
    }

    build_grip(mats)

    # Socket collar: the head is forged onto the shaft, so the collar is wider than the
    # shaft and slightly tapered.
    cone("Collar", 0.205, 0.22, 1.04, mats["accent"])
    cylinder("CollarRing", 0.215, 0.045, 1.14, mats["body"], vertices=14)

    pick = loft_arm("PickArm", spec["pick"], mats["body"], bevel=0.014)
    adze = loft_arm("AdzeArm", spec["adze"], mats["body"], bevel=0.014)
    # The last section of each arm is a short bright cutting tip, not a second full
    # blade. A duplicate outline loft poked through the body and read as a white
    # plate, so the edge now lives only where the metal is actually sharpened.
    pick_tip = [(y, z, hh * 1.05, hw * 1.05) for y, z, hh, hw in spec["pick"][-2:]]
    adze_tip = [(y, z, hh * 1.05, hw * 1.05) for y, z, hh, hw in spec["adze"][-2:]]
    loft_arm("PickTip", pick_tip, mats["edge"], bevel=0.008)
    loft_arm("AdzeTip", adze_tip, mats["edge"], bevel=0.008)
    pick.name = "PickArm"
    adze.name = "AdzeArm"

    # Tier hardware. All project-authored shapes.
    if spec["key"] == "steel":
        for side in (-1, 1):
            box("Cheek_%d" % side, (0.055, 0.34, 0.20), (0.098 * side, -0.34, 1.36), mats["edge"])
        for index, y in enumerate((-0.52, -0.24, 0.16, 0.44)):
            for side in (-1, 1):
                rivet_x("Rivet_%d_%d" % (index, side), 0.100 * side, y, 1.34, mats["accent"])
    elif spec["key"] == "titanium":
        for index, y in enumerate((-0.62, -0.30, 0.10, 0.42)):
            for side in (-1, 1):
                box(
                    "SweptCheek_%d_%d" % (index, side),
                    (0.038, 0.11, 0.13),
                    (0.072 * side, y, 1.33 + index * 0.012),
                    mats["edge"],
                )
        # Hollow spine: two thin rails instead of a solid mid section.
        box("SpineRail", (0.16, 0.30, 0.035), (0.0, -0.10, 1.47), mats["body"])
    elif spec["key"] == "obsidian":
        for side in (-1, 1):
            box("BrassJaw_%d" % side, (0.065, 0.26, 0.24), (0.152 * side, -0.18, 1.32), mats["accent"])
        for index, y in enumerate((-0.56, -0.28, 0.20, 0.46)):
            for side in (-1, 1):
                rivet_x("ObsidianRivet_%d_%d" % (index, side), 0.158 * side, y, 1.36, mats["accent"])
        for side in (-1, 1):
            box("RuneBar_%d" % side, (0.045, 0.075, 0.19), (0.090 * side, -0.40, 1.38), mats["core"])
    elif spec["key"] == "void":
        for side in (-1, 1):
            box("VoidJaw_%d" % side, (0.070, 0.34, 0.10), (0.120 * side, -0.10, 1.52), mats["accent"])
        box("VoidNotch", (0.11, 0.16, 0.06), (0.0, 0.02, 1.585), mats["body"])

    # A dark bezel around the gem stops the emissive face from reading as a white
    # sheet at hero angle; the crystal keeps a small, bright, readable apex.
    bezel = cylinder("CoreBezel", 0.140, 0.06, 1.10, mats["body"], vertices=12, location_y=-0.18)
    # Turn the disc so it faces the seam (-Y) and the gem sits in its mouth.
    bezel.rotation_euler[0] = math.radians(90)
    # The gem is a small, inset apex in the bezel. A large emissive diamond read as a
    # white sheet under the head at hero angle, so the size is deliberately modest.
    core = octa_core("CollarCore", 1.11, spec["core_y"], spec["core_size"] * 0.62, mats["core"])
    core.name = "CollarCore"
    if spec["key"] == "void":
        floating = octa_core("FloatingCore", 1.38, -0.34, spec["core_size"] * 0.62, mats["core"])
        floating.name = "FloatingCore"
    # Emissive rune ring under the collar, so the core colour reads from the side.
    cylinder("RuneRing", 0.196, 0.028, 0.94, mats["core"], vertices=14)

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

    dims = model.dimensions
    if abs(dims.z - LENGTH) > 0.03:
        raise RuntimeError("%s height is %.3f, expected %.3f" % (spec["key"], dims.z, LENGTH))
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
        background.inputs["Color"].default_value = (0.012, 0.02, 0.032, 1.0)
        background.inputs["Strength"].default_value = 0.45

    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -1.78))
    ground = bpy.context.object
    ground.name = "PreviewGround"
    assign(ground, material("Preview Ground", (0.028, 0.042, 0.058), roughness=0.42))

    for name, loc, energy, size, color in (
        ("Key", (3.8, -5.0, 5.8), 900, 4.0, (1.0, 0.84, 0.64)),
        ("Fill", (-3.8, -1.5, 2.6), 420, 3.2, (0.46, 0.70, 1.0)),
        ("Rim", (0.8, 4.4, 4.4), 700, 2.6, (0.54, 0.8, 1.0)),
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
    scene.cycles.samples = 16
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
        ("hero", (3.4, -6.2, 3.0), (0, -0.1, 0.45), None, 56),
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
    if abs(height - LENGTH) > 0.04:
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
