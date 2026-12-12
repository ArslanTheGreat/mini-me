"""Build the five Hidden Gems pickaxe tiers from parameters, headless.

One tier = one game mesh, straight to budget: blockout in code, detail only on the head and the
grip, one 1024 texture set (colour + normal, baked in Cycles), and the glow on the gem socket.

The head shape changes per tier, so the silhouette changes: a plain blocky pick, a claw, a
chisel, a fang and a crystal. The handle is the same on all five (z -2.28 to 1.62, origin at the
grip point), because the swing timing is built around that length.

Run (one tier):
  .tools/blender-run --background --python tools/blender/pickaxe.py -- --tier starter
Run (all five, with renders and the bake):
  .tools/blender-run --background --python tools/blender/pickaxe.py -- --all

Outputs, under projects/hidden-gems/assets/pickaxes/tiers/:
  <tier>.glb                 the game mesh, textures embedded
  <tier>-colour.png          the baked 1024 base colour
  <tier>-normal.png          the baked 1024 tangent-space normal
  render-<tier>-15m.png      15 m away
  render-<tier>-arm.png      arm's length
  render-<tier>-silhouette.png  flat black, for the thumbnail sheet
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "projects", "hidden-gems", "assets", "pickaxes", "tiers")

# The handle is identical on all five tiers. The origin sits on the grip, where the hand closes;
# the swing rigs and the hold offsets are built from this, so these numbers do not move.
HANDLE_BOTTOM = -2.28
HANDLE_TOP = 1.62
GRIP_Z = (-0.62, 0.42)
HANDLE_RADIUS = 0.085

# Stated before modelling: the budget each tier may not exceed.
BUDGET = {"starter": 3000, "steel": 4200, "titanium": 5400, "obsidian": 6600, "void": 8000}

# One accent per tier, on the head. Palette colours only: warm iron, oak, leather, brass; the
# accent is a muted gem tone, never neon.
TIERS = {
    "starter": {
        "label": "Starter",
        "style": "blocky",
        "span": 1.05,
        "thickness": 0.30,
        "rivets": 3,
        "plates": 2,
        "steel": (0.56, 0.57, 0.58),
        "wood": (0.33, 0.22, 0.13),
        "leather": (0.28, 0.18, 0.10),
        "accent": (0.62, 0.36, 0.18),
        "gem": (0.72, 0.46, 0.22),
    },
    "steel": {
        "label": "Steel",
        "style": "claw",
        "span": 1.22,
        "thickness": 0.24,
        "rivets": 6,
        "plates": 3,
        "steel": (0.64, 0.67, 0.70),
        "wood": (0.30, 0.20, 0.12),
        "leather": (0.24, 0.16, 0.10),
        "accent": (0.35, 0.45, 0.55),
        "gem": (0.45, 0.60, 0.72),
    },
    "titanium": {
        "label": "Titanium",
        "style": "chisel",
        "span": 1.42,
        "thickness": 0.20,
        "rivets": 9,
        "plates": 4,
        "steel": (0.74, 0.78, 0.82),
        "wood": (0.28, 0.19, 0.12),
        "leather": (0.22, 0.15, 0.10),
        "accent": (0.28, 0.52, 0.48),
        "gem": (0.42, 0.72, 0.66),
    },
    "obsidian": {
        "label": "Obsidian",
        "style": "fang",
        "span": 1.30,
        "thickness": 0.22,
        "rivets": 12,
        "plates": 5,
        "steel": (0.16, 0.15, 0.20),
        "wood": (0.24, 0.16, 0.10),
        "leather": (0.20, 0.14, 0.09),
        "accent": (0.40, 0.28, 0.55),
        "gem": (0.58, 0.40, 0.82),
    },
    "void": {
        "label": "Void",
        "style": "crystal",
        "span": 1.52,
        "thickness": 0.26,
        "rivets": 16,
        "plates": 6,
        "steel": (0.21, 0.20, 0.27),
        "wood": (0.22, 0.15, 0.11),
        "leather": (0.18, 0.13, 0.10),
        "accent": (0.45, 0.62, 0.66),
        "gem": (0.62, 0.86, 0.90),
    },
}

ORDER = ("starter", "steel", "titanium", "obsidian", "void")


# --------------------------------------------------------------------------- mesh helpers
def bm_box(bm, centre, size, mat=0):
    cx, cy, cz = centre
    sx, sy, sz = (s / 2.0 for s in size)
    verts = [
        bm.verts.new((cx + dx * sx, cy + dy * sy, cz + dz * sz))
        for dx, dy, dz in (
            (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
            (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1),
        )
    ]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    for f in faces:
        bm.faces.new([verts[i] for i in f]).material_index = mat
    return verts


def bm_cyl(bm, centre, radius, length, axis="Z", segments=12, mat=0):
    cx, cy, cz = centre
    ring_a, ring_b = [], []
    for i in range(segments):
        a = math.tau * i / segments
        dx, dy = math.cos(a) * radius, math.sin(a) * radius
        if axis == "Z":
            ring_a.append(bm.verts.new((cx + dx, cy + dy, cz - length / 2)))
            ring_b.append(bm.verts.new((cx + dx, cy + dy, cz + length / 2)))
        elif axis == "X":
            ring_a.append(bm.verts.new((cx - length / 2, cy + dy, cz + dx)))
            ring_b.append(bm.verts.new((cx + length / 2, cy + dy, cz + dx)))
        else:
            ring_a.append(bm.verts.new((cx + dx, cy - length / 2, cz + dy)))
            ring_b.append(bm.verts.new((cx + dx, cy + length / 2, cz + dy)))
    for i in range(segments):
        j = (i + 1) % segments
        bm.faces.new([ring_a[i], ring_a[j], ring_b[j], ring_b[i]]).material_index = mat
    bm.faces.new(list(reversed(ring_a))).material_index = mat
    bm.faces.new(ring_b).material_index = mat


def bm_ring_loft(bm, rings, mat=0, cap=True):
    """Loft a list of equal-length rings of 3D points."""
    made = [[bm.verts.new(p) for p in ring] for ring in rings]
    count = len(rings[0])
    for lower, upper in zip(made, made[1:]):
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new([lower[i], lower[j], upper[j], upper[i]]).material_index = mat
    if cap:
        bm.faces.new(list(reversed(made[0]))).material_index = mat
        bm.faces.new(made[-1]).material_index = mat
    return made


def octagon(radius, z, x_scale=1.0, y_scale=1.0):
    ring = []
    for i in range(8):
        a = math.tau * i / 8 + math.tau / 16
        ring.append(Vector((math.cos(a) * radius * x_scale, math.sin(a) * radius * y_scale, z)))
    return ring


# --------------------------------------------------------------------------- the parts
def build_handle(bm, mats):
    rings = []
    count = 9
    for i in range(count):
        t = i / (count - 1)
        z = HANDLE_BOTTOM + (HANDLE_TOP - HANDLE_BOTTOM) * t
        radius = HANDLE_RADIUS + 0.02 * (1.0 - t) - 0.01 * t
        rings.append(octagon(radius, z))
    bm_ring_loft(bm, rings, mats["wood"])

    # pommel: a cap and a small crown, so the butt reads at arm's length
    bm_cyl(bm, (0, 0, HANDLE_BOTTOM - 0.04), 0.115, 0.09, segments=12, mat=mats["steel"])
    bm_cyl(bm, (0, 0, HANDLE_BOTTOM - 0.10), 0.055, 0.05, segments=8, mat=mats["accent"])

    # grip wrap: raised bands over the leather, only where the hand goes
    low, high = GRIP_Z
    bm_cyl(bm, (0, 0, (low + high) / 2), HANDLE_RADIUS + 0.012, high - low, segments=12, mat=mats["leather"])
    for i in range(5):
        z = low + 0.06 + i * (high - low - 0.12) / 4
        bm_cyl(bm, (0, 0, z), HANDLE_RADIUS + 0.024, 0.045, segments=12, mat=mats["leather"])

    # collar under the head: the clamp the head sits in
    bm_cyl(bm, (0, 0, HANDLE_TOP - 0.06), 0.125, 0.20, segments=12, mat=mats["steel"])
    for i in range(4):
        a = math.tau * i / 4 + math.pi / 4
        bm_cyl(bm, (math.cos(a) * 0.125, math.sin(a) * 0.125, HANDLE_TOP - 0.06),
               0.026, 0.16, axis="Z", segments=6, mat=mats["accent"])


def arm(bm, side, stations, mat, taper=1.0):
    """One arm of the head. A station is (t, z, half_height, half_depth): t runs 0 at the eye to
    1 at the tip, so every style is the same loft with a different curve."""
    rings = []
    for t, z, hh, hd in stations:
        x = side * t
        rings.append([
            Vector((x, hd, z + hh)), Vector((x, -hd, z + hh)),
            Vector((x, -hd, z - hh)), Vector((x, hd, z - hh)),
        ])
    bm_ring_loft(bm, rings, mat)


def head_core(bm, tier, mats):
    """The eye of the head: a block the handle passes through, and the base every arm grows from."""
    thick = tier["thickness"]
    bm_box(bm, (0, 0, HANDLE_TOP + 0.10), (0.40, thick * 2.1, 0.52), mats["steel"])
    return HANDLE_TOP + 0.10


def head_blocky(bm, tier, mats):
    """A plain blocky pick: two chunky bars, flat on top, blunt tips, a slight droop."""
    span, thick, core_z = tier["span"], tier["thickness"], head_core(bm, tier, mats)
    for side in (-1, 1):
        points = []
        steps = 6
        for i in range(steps):
            s = i / (steps - 1)
            x = span * (0.20 + 0.80 * s)
            z = core_z - 0.03 - 0.16 * s * s
            points.append((x, z, thick * (1.0 - 0.55 * s), thick * (1.0 - 0.45 * s)))
        arm(bm, side, points, mats["steel"])
        # a blunt steel cap on the tip, so the end is square in silhouette
        bm_box(bm, (side * (span + 0.03), 0, core_z - 0.19),
               (0.10, thick * 0.9, thick * 0.7), mats["accent"])


def head_claw(bm, tier, mats):
    """Two talons: out and down, hooked, with open space between them."""
    span, thick, core_z = tier["span"], tier["thickness"], head_core(bm, tier, mats)
    for side in (-1, 1):
        points = []
        steps = 8
        for i in range(steps):
            s = i / (steps - 1)
            # out fast, then down hard, then the point hooks back in: two long talons, not a bar
            x = span * (0.18 + 0.86 * s - 0.14 * max(0.0, s - 0.75) * 4)
            z = core_z - 0.06 - 1.00 * s ** 1.35
            points.append((x, z, thick * (0.95 - 0.88 * s) + 0.012, thick * (0.95 - 0.80 * s)))
        arm(bm, side, points, mats["steel"])
        bm_box(bm, (side * span * 0.92, 0, core_z - 1.02),
               (0.09, thick * 0.45, 0.12), mats["accent"])


def head_chisel(bm, tier, mats):
    """One wide flat blade on the right, a square poll on the left."""
    span, thick, core_z = tier["span"], tier["thickness"], head_core(bm, tier, mats)
    points = []
    steps = 6
    for i in range(steps):
        s = i / (steps - 1)
        x = span * (0.18 + 1.10 * s)
        # the blade grows tall and thin as it goes out: a chisel, not a bar
        z = core_z + 0.02 - 0.10 * s
        points.append((x, z, thick * (0.9 + 1.5 * s), thick * (0.95 - 0.55 * s)))
    arm(bm, 1, points, mats["steel"])
    poll = [(span * (0.16 + 0.26 * (i / 3)), core_z + 0.02, thick * (0.85 - 0.2 * i / 3),
             thick * (0.95 - 0.1 * i / 3)) for i in range(4)]
    arm(bm, -1, poll, mats["steel"])
    bm_box(bm, (span * 1.29, 0, core_z - 0.08), (0.07, thick * 0.8, thick * 2.4), mats["accent"])


def head_fang(bm, tier, mats):
    """One long fang curving down and forward, and a short counter-spike."""
    span, thick, core_z = tier["span"], tier["thickness"], head_core(bm, tier, mats)
    points = []
    steps = 8
    for i in range(steps):
        s = i / (steps - 1)
        x = span * (0.16 + 0.94 * s)
        z = core_z - 0.06 - 0.92 * s ** 1.9
        points.append((x, z, thick * (0.95 - 0.88 * s) + 0.012, thick * (0.95 - 0.8 * s) + 0.01))
    arm(bm, 1, points, mats["steel"])
    short = [(span * (0.14 + 0.42 * (i / 3)), core_z - 0.04 - 0.20 * (i / 3) ** 2,
              thick * (0.8 - 0.6 * i / 3) + 0.012, thick * (0.85 - 0.6 * i / 3)) for i in range(4)]
    arm(bm, -1, short, mats["steel"])


def head_crystal(bm, tier, mats):
    """Faceted points: a long one right, a shorter one left, both hexagonal in section."""
    span, thick, core_z = tier["span"], tier["thickness"], head_core(bm, tier, mats)
    for side, reach, drop in ((1, 1.20, 0.78), (-1, 0.62, 0.40)):
        rings = []
        steps = 6
        for i in range(steps):
            s = i / (steps - 1)
            x = side * span * reach * (0.16 + 0.84 * s)
            z = core_z - 0.02 - drop * s ** 1.6
            w = thick * (1.0 - 0.88 * s) + 0.012
            ring = []
            for k in range(6):
                a = math.tau * k / 6 + math.tau / 12
                ring.append(Vector((x, math.cos(a) * w * 0.9, z + math.sin(a) * w)))
            rings.append(ring)
        bm_ring_loft(bm, rings, mats["steel"])
    # shards out of the crown, the crystal's tell at 15 m
    for i in range(3):
        a = math.tau * i / 3 + 0.4
        bm_cyl(bm, (math.cos(a) * 0.26, math.sin(a) * 0.12, core_z + 0.32),
               0.055, 0.46, segments=4, mat=mats["accent"])


HEADS = {
    "blocky": head_blocky,
    "claw": head_claw,
    "chisel": head_chisel,
    "fang": head_fang,
    "crystal": head_crystal,
}


def build_details(bm, tier, mats):
    span, thick = tier["span"], tier["thickness"]
    core_z = HANDLE_TOP + 0.10

    # riveted plates on the head cheeks, one pair per plate in the tier's row
    for i in range(tier["plates"]):
        t = -0.55 + 1.10 * (i / max(1, tier["plates"] - 1))
        for side in (-1, 1):
            bm_box(bm, (t * span * 0.55, side * thick * 1.02, core_z),
                   (span * 0.22, 0.03, 0.30), mats["accent"])

    # rivets on those plates, alternating sides so the head reads as bolted
    for i in range(tier["rivets"]):
        side = -1 if i % 2 == 0 else 1
        n = i // 2
        t = -0.55 + 1.10 * ((n % max(1, tier["plates"])) / max(1, tier["plates"] - 1)) if tier["plates"] > 1 else 0.0
        bm_cyl(bm, (t * span * 0.55, side * thick * 1.06, core_z),
               0.030, 0.05, axis="Y", segments=8, mat=mats["steel"])

    # one gem socket, on the head centre, with the only glow in the model
    bm_box(bm, (0, 0, core_z + 0.30), (0.34, 0.28, 0.10), mats["accent"])
    gem = bmesh.new()
    bmesh.ops.create_icosphere(gem, subdivisions=1, radius=0.12)
    for v in gem.verts:
        v.co.z *= 1.25
        v.co += Vector((0, 0, core_z + 0.40))
    _append(bm, gem, mats["gem"])
    gem.free()


def _append(bm, other, mat_index):
    vmap = {}
    for v in other.verts:
        vmap[v] = bm.verts.new(v.co)
    for f in other.faces:
        try:
            bm.faces.new([vmap[v] for v in f.verts]).material_index = mat_index
        except ValueError:
            pass


# --------------------------------------------------------------------------- materials and UV
def make_materials(tier):
    names = {"steel": 0, "wood": 0, "leather": 0, "accent": 0, "gem": 0}
    mats, index = {}, {}
    for i, key in enumerate(("steel", "wood", "leather", "accent", "gem")):
        mat = bpy.data.materials.new(f"{tier['label']}-{key}")
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        r, g, b = tier[key]
        bsdf.inputs["Base Color"].default_value = (r, g, b, 1.0)
        bsdf.inputs["Roughness"].default_value = {
            "steel": 0.38, "wood": 0.72, "leather": 0.82, "accent": 0.35, "gem": 0.20,
        }[key]
        bsdf.inputs["Metallic"].default_value = {"steel": 0.55, "accent": 0.45, "gem": 0.1}.get(key, 0.0)
        if key == "gem":
            # the only emission in the model: the gem socket
            bsdf.inputs["Emission Color"].default_value = (r, g, b, 1.0)
            bsdf.inputs["Emission Strength"].default_value = 2.0
        mats[key] = mat
        index[key] = i
        names[key] = i
    return mats, index


def add_bake_targets(mats, image):
    """Every material gets the bake image as its active node, so one bake covers the whole mesh."""
    for mat in mats.values():
        nodes = mat.node_tree.nodes
        node = nodes.new("ShaderNodeTexImage")
        node.image = image
        nodes.active = node
        node.select = True


def unwrap(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")


# --------------------------------------------------------------------------- scene and render
def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_render(samples=24, size=768):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = size
    scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"


def add_studio(objects, background=(0.06, 0.06, 0.07)):
    world = bpy.data.worlds.new("W")
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (*background, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.6

    key = bpy.data.lights.new("Key", type="AREA")
    key.energy = 900
    key.size = 3.0
    key_obj = bpy.data.objects.new("Key", key)
    key_obj.location = (3.2, -3.0, 4.2)
    key_obj.rotation_euler = (math.radians(52), 0, math.radians(46))
    bpy.context.collection.objects.link(key_obj)

    fill = bpy.data.lights.new("Fill", type="AREA")
    fill.energy = 260
    fill.size = 4.0
    fill_obj = bpy.data.objects.new("Fill", fill)
    fill_obj.location = (-3.6, 2.4, 2.2)
    fill_obj.rotation_euler = (math.radians(70), 0, math.radians(-130))
    bpy.context.collection.objects.link(fill_obj)


def render_from(name, location, look_at, ortho_scale=None, lens=60):
    cam_data = bpy.data.cameras.new("Cam")
    if ortho_scale:
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = ortho_scale
    else:
        cam_data.lens = lens
    cam = bpy.data.objects.new("Cam", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = location
    direction = Vector(look_at) - Vector(location)
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam
    bpy.context.scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)


def silhouette_of(obj, tier_key):
    """A flat black pass: pretend the model is one emission-free black shape."""
    black = bpy.data.materials.new("Silhouette")
    black.use_nodes = True
    nodes = black.node_tree.nodes
    for n in list(nodes):
        nodes.remove(n)
    out = nodes.new("ShaderNodeOutputMaterial")
    emit = nodes.new("ShaderNodeEmission")
    emit.inputs[0].default_value = (0, 0, 0, 1)
    emit.inputs[1].default_value = 0
    black.node_tree.links.new(emit.outputs[0], out.inputs[0])

    saved = [slot.material for slot in obj.material_slots]
    for slot in obj.material_slots:
        slot.material = black
    world = bpy.context.scene.world
    bg = world.node_tree.nodes["Background"]
    old = tuple(bg.inputs[0].default_value)
    old_strength = bg.inputs[1].default_value
    bg.inputs[0].default_value = (1, 1, 1, 1)
    bg.inputs[1].default_value = 3.0
    bpy.context.scene.render.film_transparent = False
    render_from(f"render-{tier_key}-silhouette.png", (0, -14, 2.2), (0, 0, 0.2), ortho_scale=4.6)
    bpy.context.scene.render.film_transparent = True
    render_from(f"render-{tier_key}-silhouette-alpha.png", (0, -14, 2.2), (0, 0, 0.2), ortho_scale=4.6)
    bg.inputs[0].default_value = old
    bg.inputs[1].default_value = old_strength
    for slot, mat in zip(obj.material_slots, saved):
        slot.material = mat


# --------------------------------------------------------------------------- bake
def bake_textures(obj, mats, tier_key):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 1
    scene.cycles.use_denoising = False

    colour = bpy.data.images.new(f"{tier_key}-colour", 1024, 1024, alpha=False)
    normal = bpy.data.images.new(f"{tier_key}-normal", 1024, 1024, alpha=False, float_buffer=False)
    normal.colorspace_settings.name = "Non-Color"

    add_bake_targets(mats, colour)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    scene.cycles.bake_type = "DIFFUSE"
    bake = scene.render.bake
    bake.use_pass_direct = False
    bake.use_pass_indirect = False
    bake.use_pass_color = True
    bake.margin = 8
    bpy.ops.object.bake(type="DIFFUSE")
    colour.filepath_raw = os.path.join(OUT, f"{tier_key}-colour.png")
    colour.file_format = "PNG"
    colour.save()

    # a tangent-space normal from a subdivided, bevelled copy of the same mesh
    high_bm = bmesh.new()
    high_bm.from_mesh(obj.data)
    bmesh.ops.subdivide_edges(high_bm, edges=high_bm.edges[:], cuts=1, use_grid_fill=True)
    for v in high_bm.verts:
        v.co += v.normal * 0.006
    high_me = bpy.data.meshes.new(f"{tier_key}-high")
    high_bm.to_mesh(high_me)
    high_bm.free()
    high = bpy.data.objects.new(f"{tier_key}-high", high_me)
    bpy.context.collection.objects.link(high)
    high.location = obj.location

    add_bake_targets(mats, normal)
    bpy.ops.object.select_all(action="DESELECT")
    high.select_set(True)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.context.scene.render.bake.use_selected_to_active = True
    bpy.context.scene.render.bake.cage_extrusion = 0.08
    bpy.ops.object.bake(type="NORMAL")
    normal.filepath_raw = os.path.join(OUT, f"{tier_key}-normal.png")
    normal.file_format = "PNG"
    normal.save()
    bpy.data.objects.remove(high, do_unlink=True)
    return colour, normal


def hook_textures(mats, colour, normal):
    for mat in mats.values():
        tree = mat.node_tree
        bsdf = tree.nodes["Principled BSDF"]
        for node in list(tree.nodes):
            if node.type == "TEX_IMAGE":
                tree.nodes.remove(node)
        tex = tree.nodes.new("ShaderNodeTexImage")
        tex.image = colour
        tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        ntex = tree.nodes.new("ShaderNodeTexImage")
        ntex.image = normal
        nmap = tree.nodes.new("ShaderNodeNormalMap")
        tree.links.new(ntex.outputs["Color"], nmap.inputs["Color"])
        tree.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])


# --------------------------------------------------------------------------- one tier
def build_tier(key, bake=True, render=True):
    tier = TIERS[key]
    os.makedirs(OUT, exist_ok=True)
    clear_scene()
    mats, index = make_materials(tier)

    bm = bmesh.new()
    build_handle(bm, index)
    HEADS[tier["style"]](bm, tier, index)
    build_details(bm, tier, index)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    mesh = bpy.data.meshes.new(f"Pickaxe_{tier['label']}")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(f"Pickaxe_{tier['label']}", mesh)
    bpy.context.collection.objects.link(obj)
    for slot_key in ("steel", "wood", "leather", "accent", "gem"):
        obj.data.materials.append(mats[slot_key])
    # the model is one object, origin at the grip point, handle along Z as the old files were
    obj.location = (0, 0, 0)

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    unwrap(obj)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))

    if bake:
        colour, normal = bake_textures(obj, mats, key)
        hook_textures(mats, colour, normal)
        colour.pack()
        normal.pack()

    glb = os.path.join(OUT, f"{key}.glb")
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=glb, export_format="GLB", use_selection=True,
        export_apply=True, export_yup=True,
    )

    tris = sum(len(p.vertices) - 2 for p in obj.data.polygons)
    size = os.path.getsize(glb)

    if render:
        setup_render()
        add_studio([obj])
        # 15 m: the distance the research says the shape must read from
        render_from(f"render-{key}-15m.png", (7.5, -12.0, 3.4), (0, 0, 0.1))
        # arm's length: the detail has to hold up close, so the frame is the head and the grip
        render_from(f"render-{key}-arm.png", (0.95, -2.55, 2.05), (0, 0, 1.42), lens=38)
        silhouette_of(obj, key)

    result = {"tier": key, "triangles": tris, "budget": BUDGET[key], "glb_bytes": size,
              "style": tier["style"], "span": tier["span"]}
    result["over_budget"] = tris > BUDGET[key]
    print("RESULT " + json.dumps(result))
    return result


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--tier", choices=ORDER)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--no-bake", action="store_true")
    parser.add_argument("--no-render", action="store_true")
    args = parser.parse_args(argv)

    keys = ORDER if args.all else (args.tier or "starter",)
    results = []
    for key in keys:
        results.append(build_tier(key, bake=not args.no_bake, render=not args.no_render))
    # merge with the earlier runs, so building one tier does not wipe the other four from the sheet
    path = os.path.join(OUT, "tiers.json")
    merged = {}
    if os.path.exists(path):
        try:
            for row in json.load(open(path, encoding="utf-8")):
                merged[row["tier"]] = row
        except (ValueError, KeyError):
            merged = {}
    for row in results:
        merged[row["tier"]] = row
    ordered = [merged[key] for key in ORDER if key in merged]
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(ordered, handle, indent=2)
    print("ALL DONE " + json.dumps(results))


if __name__ == "__main__":
    main()
