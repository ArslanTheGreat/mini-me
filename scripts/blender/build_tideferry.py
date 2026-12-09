"""Build the original Hidden Gems Tideferry mesh in headless Blender 4.5.

Run through scripts/blender/run_blender.sh:
  bash scripts/blender/run_blender.sh --background --python scripts/blender/build_tideferry.py

The model is authored at 1 Blender unit = 1 Roblox stud. Blender is Z-up, with +Y as the
source bow direction. The generator rotates the joined model 180 degrees so the bow is -Y,
which lands on Roblox -Z (chassis LookVector) after the glTF import; there is no runtime
orientation guess. The ship is double-ended so a 90-degree long-axis correction cannot
reverse the steering.
"""

import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "projects", "hidden-gems", "assets", "original", "tideferry")
BLEND_PATH = os.path.join(OUT_DIR, "tideferry.blend")
GLB_PATH = os.path.join(OUT_DIR, "tideferry.glb")
PREVIEW_PATH = os.path.join(OUT_DIR, "tideferry-preview.png")
FRONT_PATH = os.path.join(OUT_DIR, "tideferry-front.png")
SIDE_PATH = os.path.join(OUT_DIR, "tideferry-side.png")
TOP_PATH = os.path.join(OUT_DIR, "tideferry-top.png")
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (
        bpy.data.meshes,
        bpy.data.materials,
        bpy.data.cameras,
        bpy.data.lights,
        bpy.data.curves,
    ):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)


def material(name, color, metallic=0.0, roughness=0.55, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    mat.diffuse_color = (*color, 1.0)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if not bsdf:
        return mat
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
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


def box(name, size, location, mat, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (size[0], size[1], size[2])
    obj.rotation_euler = rotation
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return assign(obj, mat)


def cylinder(name, radius, depth, location, mat, rotation=(0, 0, 0), vertices=10):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=radius,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return assign(obj, mat)


def triangle_prism(name, points, thickness, mat):
    """A triangular sail panel with real thickness, so it renders from both sides."""
    y_front = points[0][1] - thickness / 2.0
    y_back = points[0][1] + thickness / 2.0
    verts = []
    for x, _y, z in points:
        verts.append((x, y_front, z))
    for x, _y, z in points:
        verts.append((x, y_back, z))
    faces = [
        (0, 2, 1),
        (3, 4, 5),
        (0, 1, 4, 3),
        (1, 2, 5, 4),
        (2, 0, 3, 5),
    ]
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


def hull(mats):
    # (Y position, half-width, bottom Z, deck Z). Duplicated in assets/specs/tideferry.md.
    sections = [
        (-6.6, 0.35, -0.30, 0.75),
        (-6.0, 2.2, -0.75, 0.75),
        (-4.8, 3.35, -1.15, 0.75),
        (-2.0, 4.2, -1.35, 0.80),
        (1.8, 4.2, -1.35, 0.80),
        (4.8, 3.35, -1.15, 0.90),
        (6.7, 2.35, -0.85, 1.00),
        (7.9, 0.22, -0.30, 0.76),
    ]
    verts = []
    for y, half, bottom, deck in sections:
        verts.extend(
            [
                (-half, y, bottom),
                (half, y, bottom),
                (half, y, deck),
                (-half, y, deck),
            ]
        )
    faces = []
    last = len(sections) - 1
    for i in range(last):
        a = i * 4
        b = (i + 1) * 4
        faces.extend(
            [
                (a, a + 1, b + 1, b),          # bottom
                (a + 3, b + 3, b + 2, a + 2),  # top
                (a, b, b + 3, a + 3),          # left
                (a + 1, a + 2, b + 2, b + 1),  # right
            ]
        )
    faces.extend([(0, 3, 2, 1), (last * 4, last * 4 + 1, last * 4 + 2, last * 4 + 3)])
    mesh = bpy.data.meshes.new("TideferryHullMesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("Hull", mesh)
    bpy.context.collection.objects.link(obj)
    return assign(obj, mats["hull"])


def build_model():
    mats = {
        "hull": material("Hull Teal", (0.032, 0.155, 0.195), metallic=0.25, roughness=0.42),
        "hull_light": material("Hull Trim", (0.12, 0.42, 0.47), metallic=0.2, roughness=0.5),
        "wood": material("Warm Wood", (0.095, 0.045, 0.023), roughness=0.7),
        "deck": material("Deck Sand", (0.48, 0.31, 0.14), roughness=0.72),
        "sail": material("Ivory Sail", (0.83, 0.73, 0.54), roughness=0.82),
        "jib": material("Pale Jib", (0.55, 0.79, 0.76), roughness=0.8),
        "fabric": material("Canopy White", (0.80, 0.86, 0.84), roughness=0.86),
        "brass": material("Brass", (0.78, 0.45, 0.075), metallic=0.75, roughness=0.3),
        "glass": material("Sea Glass", (0.30, 0.68, 0.72), metallic=0.1, roughness=0.18),
        "cargo": material("Cargo Crate", (0.34, 0.17, 0.08), roughness=0.78),
        "rope": material("Rope", (0.42, 0.30, 0.13), roughness=0.9),
        "lamp": material(
            "Lantern Glow",
            (1.0, 0.62, 0.16),
            metallic=0.0,
            roughness=0.35,
            emission=(1.0, 0.42, 0.07),
            emission_strength=4.0,
        ),
        "pennant": material("Pennant Coral", (0.82, 0.16, 0.07), roughness=0.8),
    }

    hull(mats)
    box("Deck", (7.35, 12.35, 0.18), (0, 0.05, 0.80), mats["deck"])
    box("DeckTrimLeft", (0.28, 12.6, 0.16), (-3.82, 0.0, 1.35), mats["hull_light"])
    box("DeckTrimRight", (0.28, 12.6, 0.16), (3.82, 0.0, 1.35), mats["hull_light"])
    box("GunwaleLeft", (0.20, 12.4, 0.20), (-3.96, 0.0, 1.25), mats["wood"])
    box("GunwaleRight", (0.20, 12.4, 0.20), (3.96, 0.0, 1.25), mats["wood"])

    # Plank lines keep the deck readable without a texture.
    for y in (-5.2, -3.9, -2.6, -1.3, 0.0, 1.3, 2.6, 3.9, 5.2):
        box("DeckSeam_%s" % y, (7.1, 0.10, 0.025), (0, y, 0.90), mats["wood"])

    box("SternRudder", (0.24, 0.85, 1.55), (0, -6.85, -0.55), mats["wood"])
    cylinder("Bowsprit", 0.12, 2.4, (0, 7.35, 1.10), mats["wood"], rotation=(math.radians(90), 0, 0), vertices=8)

    # Canopy and cabin posts. The deck remains open in front of it for the four seats.
    for x in (-2.72, 2.72):
        for y in (-3.3, 1.85):
            # Tall posts keep the raised cabin roof above a seated player's head.
            box("CanopyPost", (0.18, 0.18, 4.55), (x, y, 3.0), mats["wood"])
    box("CanopyRoof", (6.15, 5.7, 0.25), (0, -0.7, 5.25), mats["fabric"])
    box("CanopyTrim", (6.35, 5.9, 0.10), (0, -0.7, 5.06), mats["hull_light"])
    box("CanopySideGlassL", (0.08, 4.55, 2.2), (-2.64, -0.7, 3.65), mats["glass"])
    box("CanopySideGlassR", (0.08, 4.55, 2.2), (2.64, -0.7, 3.65), mats["glass"])

    # Mast, boom and rig. The mast is stepped on the cabin roof so it clears all four seats.
    cylinder("Mast", 0.23, 5.5, (0, 1.8, 6.65), mats["wood"], vertices=10)
    box("MastStep", (0.8, 0.8, 0.22), (0, 1.8, 5.24), mats["wood"])
    box("Boom", (6.25, 0.17, 0.17), (0, 1.8, 4.72), mats["wood"])
    triangle_prism(
        "MainSail",
        [(-3.05, 1.55, 4.80), (3.05, 1.55, 4.80), (0, 1.55, 9.10)],
        0.09,
        mats["sail"],
    )
    triangle_prism(
        "JibSail",
        [(-1.65, 4.55, 3.9), (1.65, 4.55, 3.9), (0, 4.55, 6.35)],
        0.08,
        mats["jib"],
    )
    # A simple stamped sun keeps the big sail from reading as a blank triangle.
    cylinder("SailEmblem", 0.48, 0.05, (0, 1.63, 6.75), mats["brass"], rotation=(math.radians(90), 0, 0), vertices=16)
    triangle_prism(
        "Pennant",
        [(-0.08, 2.05, 9.28), (1.25, 2.05, 9.05), (0.08, 2.05, 8.72)],
        0.05,
        mats["pennant"],
    )
    cylinder("MastheadLamp", 0.22, 0.35, (0, 1.8, 9.48), mats["lamp"], vertices=10)

    # Cargo sits on a raised stern rack, above the 3.3-stud seat top. The posts are outboard
    # of the 2.4-stud seat width, so no crate, brass band or rope enters a seat volume.
    box("CargoRackDeck", (5.6, 2.4, 0.18), (0, -4.8, 2.95), mats["wood"])
    for x in (-2.8, 2.8):
        for y in (-4.0, -5.6):
            box("CargoRackPost", (0.2, 0.2, 2.1), (x, y, 1.85), mats["wood"])
    for i, (x, y) in enumerate(((-1.55, -4.8), (1.35, -4.95))):
        box("CargoCrate%d" % i, (2.35, 1.75, 1.35), (x, y, 3.72), mats["cargo"])
        box("CargoBand%d" % i, (2.42, 0.18, 1.42), (x, y, 3.72), mats["brass"])
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.64,
        minor_radius=0.10,
        major_segments=12,
        minor_segments=6,
        location=(0, -3.35, 3.12),
        rotation=(0, 0, 0),
    )
    assign(bpy.context.object, mats["rope"])
    bpy.context.object.name = "RopeCoil"

    for side in (-1, 1):
        x = 3.28 * side
        box("LanternBody", (0.38, 0.34, 0.52), (x, -5.55, 1.63), mats["brass"])
        box("LanternGlow", (0.25, 0.20, 0.34), (x, -5.55, 1.63), mats["lamp"])
        box("LanternCap", (0.44, 0.40, 0.09), (x, -5.55, 1.93), mats["brass"])

    # Bow rail and a small original gem crest.
    for side in (-1, 1):
        # Bow posts stay outboard of the 2.4-stud seat width; no crossbar spans the seats.
        box("BowRail", (0.14, 0.14, 1.1), (2.9 * side, 5.45, 1.75), mats["brass"])

    # A low part may overlap the hull/deck, but nothing else may enter the 2.4-stud-wide
    # seat band below the 3.3-stud seat top. This catches a future crate, glass or rig edit.
    exempt = ("Hull", "Deck", "DeckTrim", "Gunwale", "DeckSeam", "SternRudder", "Bowsprit")
    for obj in (item for item in bpy.context.scene.objects if item.type == "MESH"):
        corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
        min_x = min(corner.x for corner in corners)
        max_x = max(corner.x for corner in corners)
        min_z = min(corner.z for corner in corners)
        if min_z < 2.8 and max_x > -1.2 and min_x < 1.2 and not obj.name.startswith(exempt):
            raise RuntimeError("seat clearance: %s enters the four-seat band" % obj.name)
    print("TIDEFERRY_SEAT_CLEARANCE ok")

    # Join every piece into one MeshPart source. Material slots survive the join.
    pieces = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.join()
    model = bpy.context.object
    model.name = "TideferryMesh"
    # Blender +Y is the bow in source, but glTF +Z is its front and Roblox maps the imported
    # front to LookVector (-Z). Rotate once here so the bow faces the drive direction; no
    # runtime guess or 180-degree patch is needed.
    model.rotation_euler[2] = math.pi
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    for poly in model.data.polygons:
        poly.use_smooth = False
    model.data.calc_loop_triangles()
    assert_triangle_seat_clearance(model)
    return model


def assert_triangle_seat_clearance(model):
    """Check every exported triangle against the four real seat boxes after assembly scale.

    The object-level check above catches low accessories by name. This second check uses the
    actual triangles, so deleting a name from the exemption list cannot hide a collision.
    """
    mesh = model.data
    mesh.calc_loop_triangles()
    scale = 15.8 / max(model.dimensions)
    min_z = min(vertex.co.z for vertex in mesh.vertices)
    center_y = (min(vertex.co.y for vertex in mesh.vertices) + max(vertex.co.y for vertex in mesh.vertices)) / 2.0
    seat_y_min, seat_y_max = 2.1, 3.3
    seat_z_centers = (2.0, -1.5, -3.5, -5.5)
    hits = 0
    for tri in mesh.loop_triangles:
        vertices = [mesh.vertices[index].co for index in tri.vertices]
        xs = [vertex.x * scale for vertex in vertices]
        ys = [(vertex.z - min_z) * scale - 0.8 for vertex in vertices]
        zs = [(vertex.y - center_y) * scale for vertex in vertices]
        if min(ys) > seat_y_max or max(ys) < seat_y_min:
            continue
        for center_z in seat_z_centers:
            if min(xs) > 1.2 or max(xs) < -1.2:
                continue
            if min(zs) > center_z + 1.4 or max(zs) < center_z - 1.4:
                continue
            hits += 1
    if hits:
        raise RuntimeError("triangle seat clearance: %d triangles enter a seat box" % hits)
    print("TIDEFERRY_TRIANGLE_SEAT_CLEARANCE ok")


def add_preview(model, mats):
    scene = bpy.context.scene
    world = bpy.data.worlds.new("TideferryWorld") if not bpy.data.worlds else bpy.data.worlds[0]
    scene.world = world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.012, 0.035, 0.06, 1.0)
        background.inputs["Strength"].default_value = 0.45

    bpy.ops.mesh.primitive_plane_add(size=70, location=(0, 0, -1.42))
    ground = bpy.context.object
    ground.name = "PreviewWater"
    assign(ground, material("Preview Water", (0.025, 0.095, 0.12), metallic=0.1, roughness=0.22))

    bpy.ops.object.camera_add(location=(14.5, -23.0, 12.0))
    camera = bpy.context.object
    camera.name = "PreviewCamera"
    camera.data.lens = 58
    scene.camera = camera
    look_at(camera, Vector((0.0, 0.3, 3.1)))

    for name, loc, energy, size, color in (
        ("Key", (9.0, -8.0, 17.0), 1900, 10.0, (1.0, 0.82, 0.62)),
        ("Fill", (-13.0, -1.0, 9.0), 900, 9.0, (0.52, 0.78, 1.0)),
        ("Rim", (1.0, 15.0, 10.0), 1200, 8.0, (1.0, 0.55, 0.30)),
    ):
        bpy.ops.object.light_add(type="AREA", location=loc)
        light = bpy.context.object
        light.name = "Preview" + name
        light.data.energy = energy
        light.data.shape = "DISK"
        light.data.size = size
        light.data.color = color
        look_at(light, Vector((0, 0, 3.0)))

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 800
    scene.render.resolution_y = 500
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.render.filepath = PREVIEW_PATH
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass


def look_at(obj, target):
    direction = target - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def render_turnaround():
    """Render the three spec views with orthographic cameras, not a wider hero shot."""
    scene = bpy.context.scene
    scene.render.resolution_x = 640
    scene.render.resolution_y = 480
    scene.cycles.samples = 16
    views = (
        ("front", (0.0, -26.0, 5.5), (0.0, 0.0, 4.2), FRONT_PATH),
        ("side", (26.0, 0.0, 5.5), (0.0, 0.0, 4.2), SIDE_PATH),
        ("top", (0.0, 0.0, 28.0), (0.0, 0.0, 2.0), TOP_PATH),
    )
    for name, location, target, path in views:
        bpy.ops.object.camera_add(location=location)
        camera = bpy.context.object
        camera.name = "Turnaround" + name.title()
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = 18.0
        look_at(camera, Vector(target))
        scene.camera = camera
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(camera, do_unlink=True)
        print("TIDEFERRY_TURNAROUND_%s" % name.upper(), path)


def main():
    clear_scene()
    model = build_model()
    dims = tuple(round(v, 3) for v in model.dimensions)
    model.data.calc_loop_triangles()
    tris = len(model.data.loop_triangles)
    print("TIDEFERRY_DIMENSIONS", dims)
    print("TIDEFERRY_TRIANGLES", tris)
    if max(dims) > 20.0 or min(dims) < 0.1:
        raise RuntimeError("Unexpected Tideferry dimensions: %r" % (dims,))
    if tris > 6000:
        raise RuntimeError("Tideferry is over the low-poly budget: %d triangles" % tris)

    bpy.ops.object.select_all(action="DESELECT")
    model.select_set(True)
    bpy.context.view_layer.objects.active = model
    bpy.ops.export_scene.gltf(
        filepath=GLB_PATH,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
        export_materials="EXPORT",
        export_yup=True,
    )
    print("TIDEFERRY_GLB", GLB_PATH)

    mats = {mat.name: mat for mat in bpy.data.materials}
    add_preview(model, mats)
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    bpy.ops.render.render(write_still=True)
    render_turnaround()
    print("TIDEFERRY_BLEND", BLEND_PATH)
    print("TIDEFERRY_PREVIEW", PREVIEW_PATH)


if __name__ == "__main__":
    main()
