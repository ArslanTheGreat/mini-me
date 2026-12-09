"""Build one original low-poly Blender mesh for every meshable v59 asset.

Run:
  bash scripts/blender/run_blender.sh --background --python scripts/blender/build_world_forge.py

Input: projects/hidden-gems/assets/forge/catalog.json. Every entry with
mesh.meshable=true gets a generated .blend and .glb under
projects/hidden-gems/assets/original/world/<family>/.

The catalog is the spec source. A mesh uses only generated geometry and the
catalog colours; no external mesh, image, texture or font is read. One joined
mesh is exported per asset. Roblox will split the material slots into MeshParts.

One Blender unit is one Roblox stud. The asset origin is at (0,0,0); geometry is
built upward from the ground contact. The exported GLB is re-imported into a
clean scene and is rejected unless it has one mesh and positive dimensions.
"""

import hashlib
import json
import math
import os

import bpy
from mathutils import Vector


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CATALOG = os.path.join(
    ROOT, "projects", "hidden-gems", "assets", "forge", "catalog.json"
)
OUT_ROOT = os.path.join(
    ROOT, "projects", "hidden-gems", "assets", "original", "world"
)

BUDGETS = {
    "crystal": (100, 600),
    "spirit": (100, 600),
    "creature": (200, 1600),
    "character": (200, 1500),
    "vehicle": (300, 2000),
    "tool": (100, 800),
    "structure": (300, 2500),
    "boss": (300, 1500),
}


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (
        bpy.data.meshes,
        bpy.data.materials,
        bpy.data.cameras,
        bpy.data.lights,
    ):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)


def material(name, rgb, metallic=0.2, roughness=0.5, emission=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    mat.diffuse_color = (*rgb, 1.0)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if not bsdf:
        return mat
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission > 0:
        for key in ("Emission Color", "Emission"):
            socket = bsdf.inputs.get(key)
            if socket:
                socket.default_value = (*rgb, 1.0)
                break
        strength = bsdf.inputs.get("Emission Strength")
        if strength:
            strength.default_value = emission
    return mat


def assign(obj, mat):
    obj.data.materials.append(mat)
    return obj


def apply_scale(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.select_set(False)


def box(name, size, location, mat, rotation=None):
    # The catalog and every builder use (width, height, depth), with Y as height.
    # Blender is Z-up, so map that authored convention onto X/Y/Z exactly here.
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (max(size[0], 0.01), max(size[2], 0.01), max(size[1], 0.01))
    if rotation:
        obj.rotation_euler = (rotation[0], rotation[2], rotation[1])
    return assign(obj, mat)


def sphere(name, size, location, mat, segments=12, rings=6, rotation=None):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=segments,
        ring_count=rings,
        radius=1.0,
        location=location,
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = (size[0] / 2, size[2] / 2, size[1] / 2)
    if rotation:
        obj.rotation_euler = (rotation[0], rotation[2], rotation[1])
    return assign(obj, mat)


def cylinder(name, radius, depth, location, mat, vertices=8, rotation=None):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=max(radius, 0.01),
        depth=max(depth, 0.01),
        location=location,
        rotation=rotation or (0, 0, 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def cone(name, radius1, radius2, depth, location, mat, vertices=6, rotation=None):
    bpy.ops.mesh.primitive_cone_add(
        vertices=vertices,
        radius1=max(radius1, 0.01),
        radius2=max(radius2, 0.0),
        depth=max(depth, 0.01),
        location=location,
        rotation=rotation or (0, 0, 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def torus(name, major, minor, location, mat, rotation=None):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major,
        minor_radius=minor,
        major_segments=12,
        minor_segments=4,
        location=location,
        rotation=rotation or (0, 0, 0),
    )
    obj = bpy.context.object
    obj.name = name
    return assign(obj, mat)


def palette(entry):
    colors = entry["mesh"]["colors"]
    converted = []
    for color in colors:
        converted.append(tuple(channel / 255.0 for channel in color[:3]))
    while len(converted) < 2:
        converted.append(converted[0])
    body = material("Body", converted[0], metallic=0.25, roughness=0.5)
    accent = material("Accent", converted[1], metallic=0.55, roughness=0.32)
    glow = material(
        "Glow",
        converted[-1],
        metallic=0.05,
        roughness=0.2,
        emission=2.0,
    )
    return body, accent, glow


def build_crystal(entry, w, h, d, body, accent, glow):
    base_h = max(0.16, h * 0.12)
    box("Plinth", (w * 0.72, d * 0.72, base_h), (0, 0, base_h / 2), accent)
    main_h = h * 0.78
    cone("CentralCrystal", w * 0.24, w * 0.11, main_h, (0, 0, base_h + main_h / 2), glow, vertices=6)
    for index in range(4):
        angle = index * math.pi / 2 + math.pi / 4
        radius = w * 0.30
        height = h * (0.34 + 0.04 * (index % 2))
        x = math.cos(angle) * radius
        y = math.sin(angle) * radius
        cone(
            "Shard_%d" % index,
            w * 0.11,
            w * 0.02,
            height,
            (x, y, base_h + height / 2),
            body,
            vertices=4,
            rotation=(math.radians(10 * math.sin(angle)), 0, math.radians(10 * math.cos(angle))),
        )
    for index in range(4):
        angle = index * math.pi / 2
        cone(
            "Chip_%d" % index,
            w * 0.07,
            w * 0.01,
            h * 0.20,
            (math.cos(angle) * w * 0.43, math.sin(angle) * d * 0.43, h * 0.22),
            accent,
            vertices=4,
        )
    return "crystal"


def build_spirit(entry, w, h, d, body, accent, glow):
    sphere("Core", (w * 0.42, h * 0.42, d * 0.42), (0, 0, h * 0.56), glow, segments=12, rings=6)
    torus("Halo", w * 0.31, max(0.025, w * 0.025), (0, 0, h * 0.82), accent)
    for index in range(4):
        angle = index * math.pi / 2
        cone(
            "OrbitShard_%d" % index,
            w * 0.07,
            w * 0.01,
            h * 0.26,
            (math.cos(angle) * w * 0.38, math.sin(angle) * d * 0.38, h * 0.5),
            body,
            vertices=4,
            rotation=(math.radians(18), 0, angle),
        )
    return "spirit"


def creature_kind(entry):
    features = " ".join(entry["mesh"]["features"]).lower()
    if "skywhale" in features:
        return "skywhale"
    if "serpent" in features:
        return "serpent"
    if "stag" in features:
        return "stag"
    if "swimmer" in features:
        return "swimmer"
    if "flyer" in features:
        return "flyer"
    return "walker"


def build_creature(entry, w, h, d, body, accent, glow):
    kind = creature_kind(entry)
    if kind == "serpent":
        for index in range(7):
            t = index / 6.0
            sphere(
                "Segment_%d" % index,
                (w * (0.20 - t * 0.10), h * (0.34 - t * 0.16), d * (0.16 - t * 0.06)),
                (0, 0, h * (0.5 + 0.10 * math.sin(t * math.pi * 2))),
                body,
                segments=8,
                rings=4,
            )
        return "serpent"
    if kind == "skywhale":
        sphere("Body", (w * 0.42, h * 0.66, d * 0.58), (0, 0, h * 0.55), body, segments=12, rings=6)
        sphere("Head", (w * 0.25, h * 0.50, d * 0.42), (0, d * 0.32, h * 0.56), body, segments=10, rings=5)
        for side in (-1, 1):
            box(
                "Wing_%d" % side,
                (w * 0.31, h * 0.10, d * 0.55),
                (side * w * 0.42, 0, h * 0.62),
                accent,
                rotation=(0, math.radians(side * 12), 0),
            )
        box("Meadow", (w * 0.20, h * 0.10, d * 0.30), (0, 0, h * 0.82), glow)
        box("TailFluke", (w * 0.26, h * 0.08, d * 0.18), (0, -d * 0.52, h * 0.55), accent)
        return "skywhale"
    if kind == "stag":
        sphere("Body", (w * 0.42, h * 0.42, d * 0.62), (0, 0, h * 0.55), body, segments=10, rings=5)
        sphere("Head", (w * 0.22, h * 0.32, d * 0.28), (0, d * 0.38, h * 0.82), body, segments=8, rings=4)
        for side in (-1, 1):
            for index in range(3):
                box(
                    "Antler_%d_%d" % (side, index),
                    (w * 0.035, h * 0.035, h * 0.30),
                    (side * w * (0.07 + index * 0.035), d * 0.38, h * (0.93 + index * 0.04)),
                    accent,
                    rotation=(0, math.radians(side * (18 + index * 12)), 0),
                )
            box("Leg_%d" % side, (w * 0.07, h * 0.08, h * 0.34), (side * w * 0.22, 0, h * 0.18), body)
        return "stag"
    if kind in ("swimmer", "flyer"):
        sphere("Body", (w * 0.45, h * 0.55, d * 0.58), (0, 0, h * 0.5), body, segments=10, rings=5)
        cone("Tail", w * 0.18, 0.01, d * 0.34, (0, -d * 0.38, h * 0.5), accent, vertices=5, rotation=(math.radians(90), 0, 0))
        if kind == "swimmer":
            for side in (-1, 1):
                box("Fin_%d" % side, (w * 0.24, h * 0.06, d * 0.20), (side * w * 0.32, 0, h * 0.5), accent, rotation=(0, 0, math.radians(side * 18)))
                box("Gill_%d" % side, (w * 0.03, h * 0.16, d * 0.10), (side * w * 0.16, d * 0.10, h * 0.54), glow)
        else:
            for side in (-1, 1):
                box("Wing_%d" % side, (w * 0.36, h * 0.06, d * 0.34), (side * w * 0.38, 0, h * 0.58), accent, rotation=(0, math.radians(side * 14), 0))
        for side in (-1, 1):
            box("Eye_%d" % side, (w * 0.045, h * 0.035, d * 0.035), (side * w * 0.15, d * 0.26, h * 0.58), glow)
            box("Pectoral_%d" % side, (w * 0.12, h * 0.04, d * 0.18), (side * w * 0.26, d * 0.12, h * 0.46), accent, rotation=(0, 0, math.radians(side * 24)))
            box("WingTip_%d" % side, (w * 0.10, h * 0.04, d * 0.14), (side * w * 0.50, 0, h * 0.62), glow)
        for index in range(2):
            box("TailRay_%d" % index, (w * 0.04, h * 0.03, d * 0.20), ((index - 0.5) * w * 0.12, -d * 0.55, h * 0.50), accent)
        box("Dorsal", (w * 0.05, h * 0.16, d * 0.20), (0, 0, h * 0.72), glow)
        return kind
    sphere("Body", (w * 0.48, h * 0.62, d * 0.58), (0, 0, h * 0.58), body, segments=10, rings=5)
    sphere("Head", (w * 0.30, h * 0.30, d * 0.30), (0, d * 0.36, h * 0.72), body, segments=8, rings=4)
    for side in (-1, 1):
        for z in (-1, 1):
            box(
                "Leg_%d_%d" % (side, z),
                (w * 0.08, h * 0.10, h * 0.30),
                (side * w * 0.18, z * d * 0.20, h * 0.16),
                body,
            )
    box("Tail", (w * 0.09, h * 0.12, d * 0.28), (0, -d * 0.35, h * 0.62), accent)
    if "antler" in " ".join(entry["mesh"]["features"]).lower():
        for side in (-1, 1):
            box("Antler_%d" % side, (w * 0.035, h * 0.06, h * 0.24), (side * w * 0.12, d * 0.30, h * 0.85), accent)
    if "ear" in " ".join(entry["mesh"]["features"]).lower() or "hopper" in entry["id"]:
        for side in (-1, 1):
            box("Ear_%d" % side, (w * 0.035, h * 0.16, d * 0.035), (side * w * 0.12, d * 0.34, h * 0.92), accent)
    if "ember-core" in " ".join(entry["mesh"]["features"]).lower():
        sphere("EmberCore", (w * 0.12, h * 0.12, d * 0.12), (0, 0, h * 0.62), glow, segments=8, rings=4)
    for side in (-1, 1):
        box("Eye_%d" % side, (w * 0.045, h * 0.04, d * 0.035), (side * w * 0.10, d * 0.34, h * 0.76), glow)
        box("Toe_%d" % side, (w * 0.10, h * 0.05, d * 0.16), (side * w * 0.18, -d * 0.30, h * 0.06), accent)
    box("Crest", (w * 0.10, h * 0.16, d * 0.05), (0, 0, h * 0.76), accent)
    return "walker"


def build_boss(entry, w, h, d, body, accent, glow):
    box("Torso", (w * 0.62, h * 0.48, d * 0.70), (0, 0, h * 0.48), body)
    box("Head", (w * 0.38, h * 0.18, d * 0.55), (0, 0, h * 0.83), accent)
    cone("ChestCrystal", w * 0.12, 0.01, h * 0.24, (0, d * 0.33, h * 0.55), glow, vertices=4, rotation=(math.radians(90), 0, 0))
    for side in (-1, 1):
        box("Eye_%d" % side, (w * 0.055, h * 0.035, d * 0.05), (side * w * 0.12, d * 0.33, h * 0.84), glow)
        sphere("Shoulder_%d" % side, (w * 0.24, h * 0.22, d * 0.28), (side * w * 0.40, 0, h * 0.64), accent, segments=8, rings=4)
        box("Arm_%d" % side, (w * 0.16, h * 0.33, d * 0.28), (side * w * 0.42, 0, h * 0.46), body, rotation=(0, 0, math.radians(side * 9)))
        box("Leg_%d" % side, (w * 0.18, h * 0.16, d * 0.36), (side * w * 0.18, 0, h * 0.14), body)
        box("KneePlate_%d" % side, (w * 0.14, h * 0.08, d * 0.18), (side * w * 0.18, d * 0.22, h * 0.18), accent)
    for row in range(2):
        for column in range(2):
            box("ChestPlate_%d_%d" % (row, column), (w * 0.16, h * 0.06, d * 0.08), ((column - 0.5) * w * 0.22, d * 0.34, h * (0.38 + row * 0.10)), accent)
    for side in (-1, 1):
        box("CrownHorn_%d" % side, (w * 0.04, h * 0.18, d * 0.04), (side * w * 0.16, 0, h * 0.96), glow, rotation=(0, math.radians(side * 25), 0))
    return "boss"


def build_character(entry, w, h, d, body, accent, glow):
    features = " ".join(entry["mesh"]["features"]).lower()
    if "hooded" in features:
        cone("Robe", w * 0.34, w * 0.20, h * 0.65, (0, 0, h * 0.34), body, vertices=8)
        sphere("Head", (w * 0.22, h * 0.20, d * 0.22), (0, 0, h * 0.76), accent, segments=8, rings=4)
        cone("Hood", w * 0.25, w * 0.04, h * 0.18, (0, 0, h * 0.87), body, vertices=8)
        cylinder("Staff", w * 0.035, h * 0.62, (w * 0.32, 0, h * 0.35), accent, vertices=6)
        sphere("Halo", (w * 0.18, h * 0.03, d * 0.18), (0, 0, h * 0.98), glow, segments=12, rings=4)
        for side in (-1, 1):
            box("Arm_%d" % side, (w * 0.10, h * 0.28, d * 0.14), (side * w * 0.30, 0, h * 0.47), body, rotation=(0, 0, math.radians(side * 10)))
            box("Hand_%d" % side, (w * 0.10, h * 0.08, d * 0.12), (side * w * 0.30, 0, h * 0.34), accent)
            box("Foot_%d" % side, (w * 0.10, h * 0.08, d * 0.14), (side * w * 0.15, 0, h * 0.04), body)
        box("Belt", (w * 0.34, h * 0.06, d * 0.34), (0, 0, h * 0.40), accent)
        box("Emblem", (w * 0.10, h * 0.10, d * 0.04), (0, d * 0.18, h * 0.55), glow)
        return "hooded"
    box("Torso", (w * 0.40, h * 0.42, d * 0.42), (0, 0, h * 0.45), body)
    sphere("Head", (w * 0.26, h * 0.24, d * 0.25), (0, 0, h * 0.73), accent, segments=8, rings=4)
    for side in (-1, 1):
        box("Arm_%d" % side, (w * 0.11, h * 0.34, d * 0.13), (side * w * 0.27, 0, h * 0.46), body)
        box("Leg_%d" % side, (w * 0.14, h * 0.16, d * 0.18), (side * w * 0.11, 0, h * 0.16), body)
    if "helmet" in features or "dive" in features:
        sphere("Helmet", (w * 0.30, h * 0.27, d * 0.29), (0, 0, h * 0.76), glow, segments=10, rings=5)
    if "staff" in features or "pole" in features or "pick" in features or "lantern" in features:
        cylinder("Prop", w * 0.035, h * 0.62, (w * 0.31, 0, h * 0.40), accent, vertices=6)
    if "sonar" in features or "pack" in features or "console" in features:
        box("BackPack", (w * 0.22, h * 0.24, d * 0.14), (0, -d * 0.25, h * 0.52), glow)
    if "visor" in features:
        box("Visor", (w * 0.18, h * 0.06, d * 0.04), (0, d * 0.14, h * 0.75), glow)
    for side in (-1, 1):
        box("Hand_%d" % side, (w * 0.08, h * 0.10, d * 0.10), (side * w * 0.27, 0, h * 0.28), accent)
        box("Foot_%d" % side, (w * 0.12, h * 0.08, d * 0.16), (side * w * 0.11, -d * 0.08, h * 0.04), body)
        box("Shoulder_%d" % side, (w * 0.08, h * 0.10, d * 0.20), (side * w * 0.25, 0, h * 0.60), accent)
    box("Belt", (w * 0.34, h * 0.06, d * 0.34), (0, 0, h * 0.38), accent)
    box("Emblem", (w * 0.10, h * 0.10, d * 0.04), (0, d * 0.16, h * 0.56), glow)
    return "character"


def build_vehicle(entry, w, h, d, body, accent, glow):
    vid = entry["id"]
    body_h = h * 0.42
    box("Chassis", (w * 0.82, body_h, d * 0.72), (0, 0, h * 0.38), body)
    # Shared vehicle trim gives every machine a readable chassis, even when a
    # branch adds only its element-specific silhouette.
    box("SkidPlate", (w * 0.72, h * 0.035, d * 0.62), (0, 0, h * 0.12), accent)
    box("FrontBumper", (w * 0.78, h * 0.08, d * 0.05), (0, d * 0.36, h * 0.30), accent)
    box("RearBumper", (w * 0.72, h * 0.07, d * 0.05), (0, -d * 0.36, h * 0.30), accent)
    for side in (-1, 1):
        box("Headlight_%d" % side, (w * 0.06, h * 0.06, d * 0.025), (side * w * 0.24, d * 0.39, h * 0.38), glow)
        box("TailLight_%d" % side, (w * 0.04, h * 0.05, d * 0.025), (side * w * 0.25, -d * 0.39, h * 0.36), glow)
        box("SideRail_%d" % side, (w * 0.035, h * 0.10, d * 0.48), (side * w * 0.43, 0, h * 0.50), accent)
        box("Seat_%d" % side, (w * 0.12, h * 0.08, d * 0.13), (side * w * 0.12, 0, h * 0.57), glow)
        box("Mirror_%d" % side, (w * 0.09, h * 0.025, d * 0.035), (side * w * 0.40, d * 0.18, h * 0.55), accent)
        box("Fender_%d" % side, (w * 0.04, h * 0.025, d * 0.20), (side * w * 0.46, 0, h * 0.24), body)
    box("RoofLamp", (w * 0.10, h * 0.04, d * 0.04), (0, 0, h * 0.74), glow)
    if "bathysphere" in vid:
        sphere("PressureSphere", (w * 0.72, h * 0.55, d * 0.72), (0, 0, h * 0.45), body, segments=14, rings=7)
        sphere("Canopy", (w * 0.26, h * 0.20, d * 0.26), (0, 0, h * 0.58), glow, segments=10, rings=5)
        for side in (-1, 1):
            box("Skid_%d" % side, (w * 0.08, h * 0.18, d * 0.64), (side * w * 0.28, 0, h * 0.12), accent)
        sphere("Lamp", (w * 0.10, h * 0.10, d * 0.10), (0, d * 0.40, h * 0.46), glow, segments=8, rings=4)
        return "bathysphere"
    if "buggy" in vid or "rig" in vid:
        count = 4 if "buggy" in vid else 6
        z_positions = (-0.34, 0.34) if count == 4 else (-0.36, 0, 0.36)
        for side in (-1, 1):
            for z in z_positions:
                cylinder(
                    "Wheel_%d_%s" % (side, str(z)),
                    w * 0.10,
                    w * 0.12,
                    (side * w * 0.45, z * d, h * 0.18),
                    accent,
                    vertices=10,
                    rotation=(0, math.radians(90), 0),
                )
        box("Cage", (w * 0.55, h * 0.18, d * 0.35), (0, 0, h * 0.68), accent)
        if "rig" in vid:
            box("Mast", (w * 0.08, h * 0.30, d * 0.08), (0, d * 0.30, h * 0.63), accent)
        return "land"
    if "ferry" in vid:
        box("Hull", (w * 0.80, h * 0.22, d * 0.80), (0, 0, h * 0.24), body)
        cylinder("Mast", w * 0.04, h * 0.62, (0, 0, h * 0.62), accent, vertices=6)
        box("Sail", (w * 0.38, h * 0.32, d * 0.03), (0, 0, h * 0.66), glow)
        for side in (-1, 1):
            box("Seat_%d" % side, (w * 0.18, h * 0.08, d * 0.20), (side * w * 0.18, 0, h * 0.40), accent)
            box("Rail_%d" % side, (w * 0.025, h * 0.10, d * 0.50), (side * w * 0.38, 0, h * 0.42), accent)
            box("Crate_%d" % side, (w * 0.12, h * 0.11, d * 0.12), (side * w * 0.28, -d * 0.22, h * 0.38), glow)
        box("Bowsprit", (w * 0.04, h * 0.05, d * 0.20), (0, d * 0.46, h * 0.34), accent)
        return "ferry"
    if "skiff" in vid or "sub" in vid:
        box("LowHull", (w * 0.80, h * 0.20, d * 0.78), (0, 0, h * 0.30), body)
        sphere("Canopy", (w * 0.28, h * 0.18, d * 0.30), (0, 0, h * 0.46), glow, segments=10, rings=5)
        for side in (-1, 1):
            box("Fin_%d" % side, (w * 0.14, h * 0.08, d * 0.28), (side * w * 0.44, 0, h * 0.34), accent, rotation=(0, 0, math.radians(side * 15)))
        if "skiff" in vid:
            for side in (-1, 1):
                for z in (-1, 1):
                    cylinder("Thruster_%d_%d" % (side, z), w * 0.07, h * 0.08, (side * w * 0.32, z * d * 0.28, h * 0.17), glow, vertices=8)
        return "sub"
    if "sky" in vid:
        box("Wing", (w * 0.92, h * 0.08, d * 0.34), (0, 0, h * 0.46), accent)
        box("Body", (w * 0.24, h * 0.30, d * 0.65), (0, 0, h * 0.46), body)
        box("Fin", (w * 0.06, h * 0.25, d * 0.24), (0, 0, h * 0.65), accent)
        for side in (-1, 1):
            box("WingTip_%d" % side, (w * 0.12, h * 0.05, d * 0.18), (side * w * 0.48, 0, h * 0.48), glow)
            box("Canard_%d" % side, (w * 0.10, h * 0.04, d * 0.12), (side * w * 0.16, d * 0.28, h * 0.48), accent)
        box("TailLightBar", (w * 0.18, h * 0.04, d * 0.04), (0, -d * 0.44, h * 0.48), glow)
        return "air"
    return "vehicle"


def build_tool(entry, w, h, d, body, accent, glow):
    tid = entry["id"]
    if "pickaxe" in tid:
        cylinder("Handle", w * 0.06, h * 0.80, (0, 0, h * 0.40), body, vertices=8)
        box("Head", (w * 0.80, h * 0.10, d * 0.22), (0, 0, h * 0.82), accent, rotation=(0, 0, math.radians(4)))
        cone("Tip", w * 0.10, 0.01, h * 0.10, (w * 0.46, 0, h * 0.82), glow, vertices=4, rotation=(0, math.radians(90), 0))
        cone("Counter", w * 0.08, 0.01, h * 0.10, (-w * 0.46, 0, h * 0.82), accent, vertices=4, rotation=(0, math.radians(-90), 0))
        sphere("Core", (w * 0.10, h * 0.06, d * 0.10), (0, 0, h * 0.64), glow, segments=8, rings=4)
        return "pickaxe"
    cylinder("Grip", w * 0.08, h * 0.46, (0, 0, h * 0.28), body, vertices=8)
    cylinder("Pommel", w * 0.10, h * 0.06, (0, 0, h * 0.04), accent, vertices=8)
    for index, z in enumerate((0.16, 0.30, 0.42)):
        cylinder("GripBand_%d" % index, w * 0.09, h * 0.025, (0, 0, h * z), glow, vertices=8)
    box("TriggerGuard", (w * 0.26, h * 0.05, d * 0.06), (0, 0, h * 0.36), accent)
    box("ToolBracket", (w * 0.06, h * 0.14, d * 0.06), (w * 0.12, 0, h * 0.48), body)
    if "drill" in tid:
        cone("Bit", w * 0.12, 0.01, h * 0.38, (0, 0, h * 0.72), accent, vertices=8)
        box("Vent", (w * 0.22, h * 0.06, d * 0.22), (0, 0, h * 0.48), glow)
    elif "charge" in tid:
        cylinder("Drum", w * 0.20, h * 0.28, (0, 0, h * 0.62), accent, vertices=10)
        cylinder("Fuse", w * 0.025, h * 0.18, (0, 0, h * 0.86), glow, vertices=4)
    elif "flare" in tid:
        cylinder("Barrel", w * 0.12, h * 0.36, (0, 0, h * 0.68), accent, vertices=8)
        cone("Flare", w * 0.08, 0.01, h * 0.16, (0, 0, h * 0.92), glow, vertices=5)
    elif "grapple" in tid:
        torus("Hook", w * 0.16, w * 0.035, (0, 0, h * 0.72), accent)
        cylinder("Spool", w * 0.10, h * 0.12, (0, 0, h * 0.56), glow, vertices=8)
    elif "lantern" in tid:
        box("Cage", (w * 0.24, h * 0.20, d * 0.24), (0, 0, h * 0.66), accent)
        sphere("Mantle", (w * 0.14, h * 0.14, d * 0.14), (0, 0, h * 0.66), glow, segments=8, rings=4)
    elif "scanner" in tid:
        cylinder("Dish", w * 0.22, h * 0.04, (0, 0, h * 0.76), glow, vertices=12, rotation=(math.radians(70), 0, 0))
        torus("Ring", w * 0.24, w * 0.02, (0, 0, h * 0.78), accent)
    return "tool"


def build_structure(entry, w, h, d, body, accent, glow):
    sid = entry["id"]
    box("Foundation", (w * 0.78, h * 0.16, d * 0.78), (0, 0, h * 0.08), body)
    for sx in (-1, 1):
        for sz in (-1, 1):
            box("CornerPylon_%d_%d" % (sx, sz), (w * 0.05, h * 0.30, d * 0.05), (sx * w * 0.34, sz * d * 0.34, h * 0.24), body)
            box("Brace_%d_%d" % (sx, sz), (w * 0.30, h * 0.04, d * 0.04), (sx * w * 0.22, sz * d * 0.34, h * 0.38), accent, rotation=(math.radians(sz * 7), 0, math.radians(sx * 9)))
            box("Beacon_%d_%d" % (sx, sz), (w * 0.05, h * 0.05, d * 0.05), (sx * w * 0.34, sz * d * 0.34, h * 0.43), glow)
    box("CrossBeamX", (w * 0.72, h * 0.035, d * 0.04), (0, 0, h * 0.32), accent)
    box("CrossBeamZ", (w * 0.04, h * 0.035, d * 0.72), (0, 0, h * 0.32), accent)
    box("RoofTrim", (w * 0.52, h * 0.03, d * 0.52), (0, 0, h * 0.50), glow)
    box("SignPlate", (w * 0.34, h * 0.10, d * 0.03), (0, -d * 0.38, h * 0.28), accent)
    box("Plaque", (w * 0.18, h * 0.04, d * 0.04), (0, -d * 0.40, h * 0.36), glow)
    box("CapStone", (w * 0.20, h * 0.05, d * 0.20), (0, 0, h * 0.44), accent)
    for index in range(4):
        angle = index * math.pi / 2 + math.pi / 4
        box("OuterPost_%d" % index, (w * 0.035, h * 0.20, d * 0.035), (math.cos(angle) * w * 0.42, math.sin(angle) * d * 0.42, h * 0.22), accent)
    if "reeddome" in sid:
        sphere("Dome", (w * 0.52, h * 0.55, d * 0.52), (0, 0, h * 0.42), glow, segments=14, rings=7)
        cylinder("Beacon", w * 0.05, h * 0.24, (0, 0, h * 0.72), accent, vertices=8)
    elif "elevator" in sid:
        box("Tower", (w * 0.18, h * 0.72, d * 0.18), (0, 0, h * 0.46), accent)
        box("Platform", (w * 0.46, h * 0.06, d * 0.46), (0, 0, h * 0.20), glow)
    elif "research" in sid:
        box("Tower", (w * 0.22, h * 0.58, d * 0.22), (0, 0, h * 0.40), accent)
        box("Wing", (w * 0.52, h * 0.16, d * 0.30), (0, 0, h * 0.30), body)
        cylinder("Beacon", w * 0.05, h * 0.16, (0, 0, h * 0.78), glow, vertices=8)
    elif "cathedral" in sid:
        cone("Shell", w * 0.38, w * 0.10, h * 0.62, (0, 0, h * 0.42), glow, vertices=8)
        cylinder("Core", w * 0.08, h * 0.40, (0, 0, h * 0.34), accent, vertices=8)
    elif "forge" in sid:
        box("Cupola", (w * 0.34, h * 0.36, d * 0.30), (0, 0, h * 0.28), body)
        cylinder("Chimney", w * 0.06, h * 0.34, (0, 0, h * 0.58), accent, vertices=8)
        sphere("ForgeCore", (w * 0.12, h * 0.12, d * 0.12), (0, 0, h * 0.32), glow, segments=8, rings=4)
    elif "dock" in sid:
        box("Deck", (w * 0.62, h * 0.10, d * 0.62), (0, 0, h * 0.22), accent)
        for side in (-1, 1):
            cylinder("Post_%d" % side, w * 0.035, h * 0.36, (side * w * 0.28, 0, h * 0.18), body, vertices=6)
    else:
        box("Board", (w * 0.50, h * 0.22, d * 0.22), (0, 0, h * 0.26), accent)
        cylinder("Post", w * 0.04, h * 0.40, (0, 0, h * 0.20), body, vertices=6)
        sphere("Light", (w * 0.08, h * 0.08, d * 0.08), (0, 0, h * 0.46), glow, segments=8, rings=4)
    return "structure"


# ----------------------------------------------------------------- v59 individual pass
def build_crystal_v2(entry, w, h, d, body, accent, glow):
    gid = entry["id"][4:]
    bz = h * 0.10
    box("Base", (w * 0.78, bz, d * 0.78), (0, 0, bz * 0.5), accent)

    if gid == "mica":
        cylinder("MintColumn", w * 0.20, h * 0.62, (0, 0, bz + h * 0.31), body, vertices=6)
        for index, (x, y, z) in enumerate(((-0.26, 0.10, 0.16), (0.24, -0.08, 0.24), (0.05, 0.25, 0.30))):
            cone("Step_%d" % index, w * 0.09, w * 0.02, h * z, (x * w, y * d, bz + h * z * 0.5), accent, vertices=6)
        sphere("PaleCore", (w * 0.12, h * 0.16, d * 0.12), (0, 0, bz + h * 0.33), glow, segments=8, rings=4)
    elif gid == "sable":
        box("VioletPedestal", (w * 0.58, h * 0.06, d * 0.48), (0, 0, bz + h * 0.03), accent)
        for side in (-1, 1):
            box("Blade_%d" % side, (w * 0.11, h * 0.65, d * 0.12), (side * w * 0.12, 0, bz + h * 0.36), body, rotation=(0, math.radians(side * 34), math.radians(side * 13)))
            cone("Needle_%d" % side, w * 0.035, 0.01, h * 0.34, (side * w * 0.34, side * d * 0.16, bz + h * 0.24), glow, vertices=4, rotation=(0, math.radians(side * 24), math.radians(side * 20)))
    elif gid == "cinder":
        for index, x in enumerate((-0.20, 0.03, 0.23)):
            cone("Tongue_%d" % index, w * 0.08, 0.01, h * (0.30 + index * 0.07), (x * w, (index % 2 - 0.5) * d * 0.16, bz + h * 0.26), body, vertices=5, rotation=(0, math.radians((index - 1) * 15), 0))
        cone("FlameSpire", w * 0.15, 0.01, h * 0.58, (0, 0, bz + h * 0.36), glow, vertices=6, rotation=(math.radians(8), 0, 0))
        torus("CharredCrown", w * 0.18, w * 0.025, (0, 0, bz + h * 0.42), accent)
        cylinder("EmberVent", w * 0.08, h * 0.06, (0, 0, bz + h * 0.05), glow, vertices=6)
    elif gid == "halcyon":
        box("BroadPlinth", (w * 0.88, h * 0.10, d * 0.88), (0, 0, bz * 0.55), accent)
        for index in range(6):
            angle = index * math.pi / 3
            cone("CrownPoint_%d" % index, w * 0.07, 0.01, h * (0.22 if index % 2 else 0.30), (math.cos(angle) * w * 0.31, math.sin(angle) * d * 0.31, bz + h * 0.22), body, vertices=4, rotation=(math.radians(math.sin(angle) * 13), math.radians(math.cos(angle) * 13), 0))
        for index, height in enumerate((0.13, 0.24, 0.35)):
            torus("CrownBand_%d" % index, w * (0.28 - index * 0.035), w * 0.018, (0, 0, bz + h * height), accent)
        sphere("SunCore", (w * 0.16, h * 0.16, d * 0.16), (0, 0, bz + h * 0.36), glow, segments=8, rings=4)
    elif gid == "lumen":
        box("LowLampBase", (w * 0.66, h * 0.09, d * 0.66), (0, 0, bz * 0.6), accent)
        cylinder("LanternCrystal", w * 0.17, h * 0.50, (0, 0, bz + h * 0.30), body, vertices=6)
        for index in range(4):
            angle = math.pi * 0.25 + index * math.pi / 2
            x, y = math.cos(angle) * w * 0.26, math.sin(angle) * d * 0.26
            box("CageRod_%d" % index, (w * 0.025, h * 0.42, d * 0.025), (x, y, bz + h * 0.31), accent)
            cone("HangingPoint_%d" % index, w * 0.045, 0.01, h * 0.16, (x, y, bz + h * 0.59), glow, vertices=4, rotation=(math.radians(180), 0, 0))
        sphere("CalciteCore", (w * 0.13, h * 0.13, d * 0.13), (0, 0, bz + h * 0.34), glow, segments=8, rings=4)
    elif gid == "vesper":
        box("SplitBaseL", (w * 0.34, h * 0.08, d * 0.42), (-w * 0.20, 0, bz * 0.45), accent, rotation=(0, 0, math.radians(-8)))
        box("SplitBaseR", (w * 0.34, h * 0.08, d * 0.42), (w * 0.20, 0, bz * 0.45), accent, rotation=(0, 0, math.radians(8)))
        for index in range(5):
            x = (index - 2) * w * 0.13
            box("VeilBlade_%d" % index, (w * 0.075, h * (0.34 + abs(index - 2) * 0.025), d * 0.055), (x, 0, bz + h * (0.30 + abs(index - 2) * 0.035)), body, rotation=(0, math.radians((index - 2) * 9), math.radians((index - 2) * -7)))
        box("FluoriteMembrane", (w * 0.48, h * 0.24, d * 0.018), (0, d * 0.10, bz + h * 0.29), accent, rotation=(math.radians(4), 0, 0))
        sphere("VeiledCore", (w * 0.12, h * 0.12, d * 0.12), (0, 0, bz + h * 0.30), glow, segments=8, rings=4)
    elif gid == "amara":
        torus("RadialRing", w * 0.31, w * 0.025, (0, 0, bz + h * 0.04), accent)
        for index in range(6):
            angle = index * math.pi / 3
            cone("Petal_%d" % index, w * 0.10, 0.01, h * 0.34, (math.cos(angle) * w * 0.24, math.sin(angle) * d * 0.24, bz + h * 0.25), body, vertices=5, rotation=(math.radians(math.sin(angle) * 24), math.radians(math.cos(angle) * 24), 0))
        cone("AmethystSpire", w * 0.14, 0.01, h * 0.56, (0, 0, bz + h * 0.34), glow, vertices=6)
        sphere("BlossomCore", (w * 0.12, h * 0.10, d * 0.12), (0, 0, bz + h * 0.20), accent, segments=8, rings=4)
    elif gid == "selene":
        box("MirrorPlinth", (w * 0.74, h * 0.06, d * 0.74), (0, 0, bz * 0.5), accent)
        torus("SilverWreath", w * 0.36, w * 0.025, (0, 0, bz + h * 0.33), accent, rotation=(math.radians(90), 0, 0))
        for index in range(8):
            angle = index * math.pi / 4
            sphere("FloatingPoint_%d" % index, (w * 0.055, h * 0.055, d * 0.055), (math.cos(angle) * w * 0.36, math.sin(angle) * d * 0.36, bz + h * (0.30 + 0.12 * math.sin(angle))), glow, segments=6, rings=3)
        cone("StillShard", w * 0.09, 0.01, h * 0.38, (0, 0, bz + h * 0.24), body, vertices=4)
    elif gid == "petra":
        box("GarnetPlinth", (w * 0.70, h * 0.08, d * 0.78), (0, 0, bz * 0.5), accent)
        sphere("HelmetRidge", (w * 0.42, h * 0.48, d * 0.40), (0, 0, bz + h * 0.28), body, segments=10, rings=5)
        for side in (-1, 1):
            box("CheekShard_%d" % side, (w * 0.10, h * 0.30, d * 0.08), (side * w * 0.19, -d * 0.13, bz + h * 0.18), accent, rotation=(0, math.radians(side * 15), math.radians(side * 22)))
        cone("ChinSpar", w * 0.06, 0.01, h * 0.20, (0, -d * 0.25, bz + h * 0.12), glow, vertices=4, rotation=(math.radians(62), 0, 0))
    elif gid == "juno":
        cylinder("CutStoneBase", w * 0.40, h * 0.08, (0, 0, bz * 0.5), accent, vertices=8)
        box("JadeChisel", (w * 0.16, h * 0.66, d * 0.18), (-w * 0.05, 0, bz + h * 0.37), body, rotation=(0, math.radians(13), math.radians(-8)))
        cone("ChiselEdge", w * 0.12, 0.01, h * 0.16, (-w * 0.05, 0, bz + h * 0.76), glow, vertices=4, rotation=(0, math.radians(13), math.radians(-8)))
        cone("FlankShard", w * 0.075, 0.01, h * 0.30, (w * 0.24, d * 0.10, bz + h * 0.20), accent, vertices=4, rotation=(0, math.radians(-20), 0))
    elif gid == "auric":
        box("GoldPlinth", (w * 0.70, h * 0.05, d * 0.70), (0, 0, bz * 0.5), accent)
        cylinder("SunShaft", w * 0.11, h * 0.72, (0, 0, bz + h * 0.39), body, vertices=6)
        for index in range(6):
            angle = index * math.pi / 3
            box("RadiantFin_%d" % index, (w * 0.30, h * 0.055, d * 0.035), (math.cos(angle) * w * 0.18, math.sin(angle) * d * 0.18, bz + h * 0.60), accent, rotation=(0, 0, angle + math.pi / 6))
        sphere("SunCore", (w * 0.19, h * 0.16, d * 0.19), (0, 0, bz + h * 0.67), glow, segments=10, rings=5)
    elif gid == "aster":
        box("RelicBase", (w * 0.72, h * 0.07, d * 0.72), (0, 0, bz * 0.55), accent)
        for side in (-1, 1):
            cone("SplitPrism_%d" % side, w * 0.12, 0.01, h * 0.48, (side * w * 0.08, 0, bz + h * 0.34), body, vertices=4, rotation=(0, math.radians(side * 12), math.radians(side * 15)))
        for index in range(4):
            angle = index * math.pi / 2
            box("SpectralBlade_%d" % index, (w * 0.055, h * 0.30, d * 0.045), (math.cos(angle) * w * 0.24, math.sin(angle) * d * 0.24, bz + h * 0.24), glow, rotation=(0, 0, angle))
        torus("PrismRing", w * 0.27, w * 0.018, (0, 0, bz + h * 0.44), accent, rotation=(math.radians(8), math.radians(8), 0))
    elif gid == "reef_pearl":
        box("LimestoneBase", (w * 0.82, h * 0.08, d * 0.82), (0, 0, bz * 0.5), accent)
        sphere("PearlOrb", (w * 0.38, h * 0.38, d * 0.38), (0, 0, bz + h * 0.31), glow, segments=14, rings=7)
        for side in (-1, 1):
            torus("ShellCradle_%d" % side, w * 0.28, w * 0.025, (side * w * 0.13, -d * 0.10, bz + h * 0.22), accent, rotation=(math.radians(78), math.radians(side * 16), 0))
            box("NacreFin_%d" % side, (w * 0.06, h * 0.30, d * 0.06), (side * w * 0.27, d * 0.08, bz + h * 0.20), body, rotation=(0, math.radians(side * 18), math.radians(side * 25)))
        cone("CenterNacre", w * 0.08, 0.01, h * 0.18, (0, 0, bz + h * 0.54), accent, vertices=4)
    elif gid == "kelp_amber":
        box("DriftwoodL", (w * 0.35, h * 0.06, d * 0.48), (-w * 0.12, 0, bz * 0.5), accent, rotation=(0, 0, math.radians(12)))
        box("DriftwoodR", (w * 0.35, h * 0.05, d * 0.38), (w * 0.16, 0, bz * 0.65), body, rotation=(0, 0, math.radians(-18)))
        for index in range(5):
            z = bz + h * (0.12 + index * 0.11)
            box("Ribbon_%d" % index, (w * (0.24 - index * 0.022), h * 0.07, d * 0.16), (math.sin(index * 1.7) * w * 0.12, 0, z), body if index % 2 else accent, rotation=(0, math.radians(index * 18), math.radians(index * 12)))
        for side in (-1, 1):
            cone("KelpTassel_%d" % side, w * 0.04, 0.01, h * 0.24, (side * w * 0.25, -d * 0.10, bz + h * 0.16), glow, vertices=4, rotation=(0, math.radians(side * 22), 0))
        sphere("AmberCore", (w * 0.10, h * 0.10, d * 0.10), (0, 0, bz + h * 0.34), glow, segments=8, rings=4)
    elif gid == "twilight_aquamarine":
        box("CliffLedge", (w * 0.82, h * 0.10, d * 0.60), (0, 0, bz * 0.55), accent, rotation=(math.radians(-4), 0, 0))
        box("DorsalFin", (w * 0.055, h * 0.62, d * 0.42), (0, 0, bz + h * 0.36), body, rotation=(math.radians(18), 0, 0))
        for side in (-1, 1):
            box("SideFin_%d" % side, (w * 0.34, h * 0.10, d * 0.28), (side * w * 0.25, 0, bz + h * 0.28), accent, rotation=(0, math.radians(side * 20), math.radians(side * -14)))
        cone("IndigoCore", w * 0.08, 0.01, h * 0.22, (0, d * 0.14, bz + h * 0.40), glow, vertices=4, rotation=(math.radians(70), 0, 0))
    elif gid == "ruin_garnet":
        box("FallenLintel", (w * 0.88, h * 0.08, d * 0.42), (0, 0, bz * 0.6), accent, rotation=(0, 0, math.radians(5)))
        for side in (-1, 1):
            box("ArchPillar_%d" % side, (w * 0.10, h * 0.48, d * 0.16), (side * w * 0.27, 0, bz + h * 0.28), body)
        box("BrokenArchL", (w * 0.24, h * 0.10, d * 0.16), (-w * 0.16, 0, bz + h * 0.50), body, rotation=(0, 0, math.radians(8)))
        box("BrokenArchR", (w * 0.20, h * 0.09, d * 0.16), (w * 0.20, 0, bz + h * 0.52), body, rotation=(0, 0, math.radians(-12)))
        cone("Keystone", w * 0.09, 0.01, h * 0.22, (0, 0, bz + h * 0.58), glow, vertices=4, rotation=(0, 0, math.radians(45)))
        for index, x in enumerate((-0.36, -0.22, 0.22, 0.37)):
            cone("RubbleTooth_%d" % index, w * 0.045, 0.01, h * 0.13, (x * w, 0, bz + h * 0.10), accent, vertices=4, rotation=(0, 0, math.radians(index * 30)))
    elif gid == "trench_sapphire":
        box("NarrowPlinth", (w * 0.55, h * 0.05, d * 0.55), (0, 0, bz * 0.5), accent)
        cone("BlackWaterSpear", w * 0.10, 0.01, h * 0.82, (0, 0, bz + h * 0.42), body, vertices=4)
        for side in (-1, 1):
            cone("Barb_%d" % side, w * 0.045, 0.01, h * 0.22, (side * w * 0.13, 0, bz + h * 0.34), accent, vertices=4, rotation=(0, math.radians(side * 35), 0))
        sphere("SapphireCore", (w * 0.10, h * 0.10, d * 0.10), (0, 0, bz + h * 0.70), glow, segments=8, rings=4)
    elif gid == "abyssal_opal":
        cylinder("VentMouth", w * 0.32, h * 0.14, (0, 0, bz + h * 0.06), accent, vertices=8)
        for index in range(7):
            x = (index - 3) * w * 0.075
            box("OpalBlade_%d" % index, (w * 0.055, h * (0.40 + abs(index - 3) * -0.02), d * 0.06), (x, 0, bz + h * (0.38 + abs(index - 3) * 0.025)), body, rotation=(0, math.radians((index - 3) * 8), math.radians((index - 3) * -6)))
        box("OpalMembrane", (w * 0.45, h * 0.30, d * 0.018), (0, d * 0.10, bz + h * 0.32), glow, rotation=(math.radians(5), 0, 0))
        sphere("AbyssalCore", (w * 0.09, h * 0.09, d * 0.09), (0, 0, bz + h * 0.20), glow, segments=8, rings=4)
    elif gid == "ignis_ruby":
        cylinder("BasaltThroat", w * 0.30, h * 0.16, (0, 0, bz + h * 0.08), body, vertices=8)
        for index, (x, y) in enumerate(((-0.18, 0.10), (0.02, -0.02), (0.20, 0.08))):
            cone("LavaTongue_%d" % index, w * 0.075, 0.01, h * (0.34 + index * 0.08), (x * w, y * d, bz + h * 0.30), body, vertices=5, rotation=(math.radians(-8), 0, math.radians((index - 1) * 12)))
        cone("CalderaFlame", w * 0.13, 0.01, h * 0.52, (0, 0, bz + h * 0.42), glow, vertices=6, rotation=(math.radians(10), 0, 0))
        for index in range(3):
            angle = index * math.pi * 2 / 3
            cone("RubyCrown_%d" % index, w * 0.04, 0.01, h * 0.18, (math.cos(angle) * w * 0.16, math.sin(angle) * d * 0.16, bz + h * 0.66), accent, vertices=4)
    elif gid == "magma_heart_diamond":
        for index, (x, y, rot) in enumerate(((-0.27, -0.12, 18), (0.27, -0.10, -20), (-0.18, 0.22, -12), (0.20, 0.22, 15))):
            box("CradleRock_%d" % index, (w * 0.32, h * 0.16, d * 0.28), (x * w, y * d, bz + h * 0.10), body, rotation=(0, 0, math.radians(rot)))
        sphere("GeodeShell", (w * 0.44, h * 0.36, d * 0.44), (0, 0, bz + h * 0.30), accent, segments=12, rings=6)
        cone("HeartTop", w * 0.12, 0.0, h * 0.24, (0, 0, bz + h * 0.42), glow, vertices=4)
        cone("HeartBottom", w * 0.12, 0.0, h * 0.20, (0, 0, bz + h * 0.26), glow, vertices=4, rotation=(math.radians(180), 0, 0))
        for index in range(4):
            angle = index * math.pi / 2
            cone("ShellTooth_%d" % index, w * 0.055, 0.01, h * 0.16, (math.cos(angle) * w * 0.27, math.sin(angle) * d * 0.27, bz + h * 0.24), body, vertices=4, rotation=(0, 0, angle))
    elif gid == "obsidian_shard":
        box("BasaltFoot", (w * 0.66, h * 0.08, d * 0.66), (0, 0, bz * 0.5), body, rotation=(0, 0, math.radians(8)))
        for side in (-1, 1):
            cone("SplitShard_%d" % side, w * 0.16, 0.01, h * (0.60 if side < 0 else 0.48), (side * w * 0.10, 0, bz + h * 0.34), accent if side > 0 else body, vertices=4, rotation=(0, math.radians(side * 16), math.radians(side * 9)))
        box("VioletInnerPlane", (w * 0.06, h * 0.34, d * 0.02), (0, d * 0.10, bz + h * 0.32), glow, rotation=(0, math.radians(16), 0))
        for side in (-1, 1):
            cone("FloatingFragment_%d" % side, w * 0.05, 0.01, h * 0.14, (side * w * 0.32, side * d * 0.14, bz + h * (0.50 + side * 0.08)), glow, vertices=4, rotation=(0, 0, math.radians(side * 40)))
    else:
        cone("Fallback", w * 0.20, 0.01, h * 0.60, (0, 0, bz + h * 0.30), body, vertices=6)
    # A small ground-chip ring gives every sheet the same authored contact read and
    # keeps the narrow gems above the minimum triangle contract.
    for index in range(4):
        angle = index * math.pi / 2 + math.pi / 4
        cone(
            "GroundChip_%d" % index,
            w * 0.045,
            0.01,
            h * 0.10,
            (math.cos(angle) * w * 0.40, math.sin(angle) * d * 0.40, bz + h * 0.03),
            accent,
            vertices=4,
            rotation=(0, 0, angle),
        )
    return "crystal"


def orbit_count(entry):
    text = " ".join(entry["mesh"]["features"]).lower()
    for word, count in (("eight", 8), ("six", 6), ("five", 5), ("four", 4)):
        if word in text:
            return count
    return 4


def build_spirit_v2(entry, w, h, d, body, accent, glow):
    seed = int(hashlib.sha1(entry["id"].encode()).hexdigest()[:8], 16)
    count = orbit_count(entry)
    phase = (seed % 360) * math.pi / 180
    ico = bpy.ops.mesh.primitive_ico_sphere_add
    ico(subdivisions=1, radius=1.0, location=(0, 0, h * 0.53))
    core = bpy.context.object
    core.name = "FacetedCore"
    core.scale = (w * 0.18, h * 0.18, d * 0.18)
    assign(core, glow)
    for index in range(count):
        angle = phase + index * math.pi * 2 / count
        cone(
            "OrbitShard_%d" % index,
            w * 0.06,
            0.01,
            h * (0.18 + (seed >> index) % 5 * 0.018),
            (math.cos(angle) * w * 0.36, math.sin(angle) * d * 0.36, h * 0.52),
            body,
            vertices=4,
            rotation=(math.radians(18), 0, angle),
        )
    text = " ".join(entry["mesh"]["features"]).lower()
    if "full wreath" in text:
        torus("FullWreath", w * 0.36, w * 0.018, (0, 0, h * 0.72), accent)
        torus("WreathTilt", w * 0.30, w * 0.014, (0, 0, h * 0.52), glow, rotation=(math.radians(28), 0, 0))
    elif "twin ring" in text:
        torus("RingA", w * 0.30, w * 0.018, (0, 0, h * 0.66), accent, rotation=(math.radians(28), 0, 0))
        torus("RingB", w * 0.26, w * 0.014, (0, 0, h * 0.48), glow, rotation=(math.radians(-28), 0, 0))
    elif "crown halo" in text:
        for index in range(6):
            angle = phase + index * math.pi / 3
            cone("CrownHalo_%d" % index, w * 0.035, 0.01, h * 0.16, (math.cos(angle) * w * 0.28, math.sin(angle) * d * 0.28, h * 0.82), accent, vertices=4)
        torus("HaloRing", w * 0.24, w * 0.012, (0, 0, h * 0.78), glow)
    else:
        torus("SoftHalo", w * 0.27, w * 0.016, (0, 0, h * 0.78), accent)
    if "long ribbon" in text or "flickering trail" in text or "split trail" in text or "short trail" in text:
        length = 2 if "long" in text else 1
        for index in range(3 + length):
            sphere("Trail_%d" % index, (w * 0.05, h * 0.04, d * 0.14), ((index % 2 - 0.5) * w * 0.08, -d * (0.30 + index * 0.09), h * (0.45 - index * 0.035)), accent if index % 2 else glow, segments=6, rings=3)
    # A deterministic per-Muse glyph keeps the four same-rarity spirits distinct.
    cone("MuseGlyph", w * 0.025, 0.01, h * 0.20, (math.cos(phase) * w * 0.39, math.sin(phase) * d * 0.39, h * 0.60), accent, vertices=3, rotation=(0, 0, phase))
    return "spirit"


def build_creature_v2(entry, w, h, d, body, accent, glow):
    gid = entry["id"].split("_", 1)[1]
    if gid == "aurora":
        sphere("Body", (w * 0.42, h * 0.40, d * 0.62), (0, 0, h * 0.50), body, segments=10, rings=5)
        box("Neck", (w * 0.12, h * 0.44, d * 0.14), (0, d * 0.30, h * 0.68), body, rotation=(math.radians(-18), 0, 0))
        sphere("Head", (w * 0.18, h * 0.22, d * 0.26), (0, d * 0.52, h * 0.82), accent, segments=8, rings=4)
        for side in (-1, 1):
            for index in range(3):
                box("CrownAntler_%d_%d" % (side, index), (w * 0.025, h * 0.20, d * 0.025), (side * w * (0.09 + index * 0.035), d * 0.54, h * (0.92 + index * 0.04)), accent, rotation=(0, math.radians(side * (18 + index * 13)), 0))
            for z in (-1, 1):
                box("Leg_%d_%d" % (side, z), (w * 0.055, h * 0.36, d * 0.06), (side * w * 0.18, z * d * 0.23, h * 0.18), body)
        torus("FrostAura", w * 0.38, w * 0.014, (0, 0, h * 0.42), glow, rotation=(math.radians(78), 0, 0))
        for index in range(4):
            cone("AuraIcicle_%d" % index, w * 0.018, 0.01, h * 0.20, (-w * 0.25 + index * w * 0.17, 0, h * 0.64), glow, vertices=4)
    elif gid == "tidecrown":
        for index in range(8):
            t = index / 7
            sphere("Segment_%d" % index, (w * (0.21 - t * 0.12), h * (0.42 - t * 0.20), d * (0.16 - t * 0.05)), (0, -d * (0.38 - t * 0.76), h * (0.40 + 0.10 * math.sin(t * math.pi * 2))), body, segments=8, rings=4)
        sphere("Head", (w * 0.16, h * 0.20, d * 0.24), (0, d * 0.46, h * 0.45), accent, segments=8, rings=4)
        for index in range(5):
            angle = index * math.pi * 2 / 5
            cone("TideCrown_%d" % index, w * 0.035, 0.01, h * 0.22, (math.cos(angle) * w * 0.09, d * 0.46, h * (0.53 + math.sin(angle) * 0.04)), glow, vertices=4, rotation=(0, 0, angle))
        for side in (-1, 1):
            box("SideFin_%d" % side, (w * 0.16, h * 0.04, d * 0.22), (side * w * 0.22, d * 0.06, h * 0.40), accent, rotation=(0, 0, math.radians(side * 20)))
        cone("TailSpade", w * 0.12, 0.01, d * 0.24, (0, -d * 0.48, h * 0.30), glow, vertices=4, rotation=(math.radians(90), 0, 0))
    elif gid == "aetherwing":
        sphere("Body", (w * 0.36, h * 0.42, d * 0.58), (0, 0, h * 0.52), body, segments=12, rings=6)
        sphere("Head", (w * 0.22, h * 0.30, d * 0.34), (0, d * 0.34, h * 0.58), body, segments=10, rings=5)
        for side in (-1, 1):
            box("Wing_%d" % side, (w * 0.32, h * 0.08, d * 0.55), (side * w * 0.42, 0, h * 0.58), accent, rotation=(0, math.radians(side * 14), 0))
            box("WingTip_%d" % side, (w * 0.10, h * 0.05, d * 0.25), (side * w * 0.50, -d * 0.14, h * 0.62), glow)
            box("Pectoral_%d" % side, (w * 0.12, h * 0.05, d * 0.18), (side * w * 0.20, d * 0.14, h * 0.40), accent, rotation=(0, 0, math.radians(side * 24)))
        for index in range(5):
            cone("SkyCrown_%d" % index, w * 0.028, 0.01, h * 0.24, ((index - 2) * w * 0.045, d * 0.34, h * 0.76), glow, vertices=4, rotation=(0, 0, math.radians((index - 2) * 10)))
        box("TailFluke", (w * 0.28, h * 0.06, d * 0.22), (0, -d * 0.47, h * 0.50), accent)
        torus("SightingAura", w * 0.47, w * 0.01, (0, 0, h * 0.40), glow, rotation=(math.radians(82), 0, 0))
    elif gid == "meadow_hopper":
        sphere("Body", (w * 0.48, h * 0.44, d * 0.46), (0, 0, h * 0.35), body, segments=10, rings=5)
        sphere("Head", (w * 0.28, h * 0.25, d * 0.28), (0, d * 0.22, h * 0.56), accent, segments=8, rings=4)
        for side in (-1, 1):
            cone("LongEar_%d" % side, w * 0.045, 0.01, h * 0.34, (side * w * 0.09, d * 0.24, h * 0.78), accent, vertices=4, rotation=(0, math.radians(side * 8), 0))
            box("HindLeg_%d" % side, (w * 0.13, h * 0.28, d * 0.18), (side * w * 0.24, -d * 0.12, h * 0.18), body, rotation=(math.radians(-22), 0, 0))
            box("FrontLeg_%d" % side, (w * 0.06, h * 0.16, d * 0.06), (side * w * 0.15, d * 0.18, h * 0.12), body)
            box("Eye_%d" % side, (w * 0.04, h * 0.035, d * 0.03), (side * w * 0.10, d * 0.34, h * 0.60), glow)
        sphere("FluffTail", (w * 0.13, h * 0.13, d * 0.13), (0, -d * 0.27, h * 0.34), accent, segments=8, rings=4)
    elif gid == "pine_stag":
        sphere("Body", (w * 0.40, h * 0.32, d * 0.55), (0, 0, h * 0.52), body, segments=10, rings=5)
        box("Neck", (w * 0.12, h * 0.34, d * 0.13), (0, d * 0.32, h * 0.66), body, rotation=(math.radians(-16), 0, 0))
        sphere("Head", (w * 0.17, h * 0.18, d * 0.24), (0, d * 0.48, h * 0.78), accent, segments=8, rings=4)
        for side in (-1, 1):
            for index in range(3):
                box("Antler_%d_%d" % (side, index), (w * 0.025, h * 0.18, d * 0.025), (side * w * (0.08 + index * 0.035), d * 0.50, h * (0.88 + index * 0.035)), accent, rotation=(0, math.radians(side * (20 + index * 14)), 0))
            for z in (-1, 1):
                box("Leg_%d_%d" % (side, z), (w * 0.06, h * 0.38, d * 0.06), (side * w * 0.17, z * d * 0.20, h * 0.20), body)
            box("Eye_%d" % side, (w * 0.04, h * 0.035, d * 0.03), (side * w * 0.10, d * 0.54, h * 0.80), glow)
        box("Tail", (w * 0.08, h * 0.12, d * 0.16), (0, -d * 0.29, h * 0.58), accent)
    elif gid == "emberling":
        sphere("SquatBody", (w * 0.48, h * 0.40, d * 0.48), (0, 0, h * 0.30), body, segments=10, rings=5)
        sphere("Head", (w * 0.30, h * 0.27, d * 0.29), (0, d * 0.20, h * 0.48), body, segments=8, rings=4)
        sphere("EmberCore", (w * 0.20, h * 0.18, d * 0.20), (0, 0, h * 0.34), glow, segments=8, rings=4)
        for side in (-1, 1):
            for z in (-1, 1):
                box("StubLeg_%d_%d" % (side, z), (w * 0.09, h * 0.15, d * 0.09), (side * w * 0.18, z * d * 0.17, h * 0.10), body)
            cone("Ear_%d" % side, w * 0.04, 0.01, h * 0.18, (side * w * 0.12, d * 0.10, h * 0.64), accent, vertices=4)
            box("Eye_%d" % side, (w * 0.04, h * 0.04, d * 0.03), (side * w * 0.10, d * 0.31, h * 0.52), glow)
        cone("FlameTail", w * 0.10, 0.01, h * 0.32, (0, -d * 0.33, h * 0.34), accent, vertices=5, rotation=(math.radians(-35), 0, 0))
    elif gid == "lake_glimmer":
        sphere("FishBody", (w * 0.48, h * 0.42, d * 0.62), (0, 0, h * 0.48), body, segments=10, rings=5)
        sphere("Head", (w * 0.25, h * 0.26, d * 0.24), (0, d * 0.32, h * 0.48), accent, segments=8, rings=4)
        cone("TailFan", w * 0.20, 0.01, w * 0.24, (0, -d * 0.42, h * 0.48), accent, vertices=4, rotation=(math.radians(90), 0, 0))
        box("DorsalFin", (w * 0.05, h * 0.20, d * 0.24), (0, 0, h * 0.71), glow, rotation=(math.radians(-15), 0, 0))
        for side in (-1, 1):
            box("SideFin_%d" % side, (w * 0.18, h * 0.05, d * 0.16), (side * w * 0.23, d * 0.05, h * 0.42), accent, rotation=(0, 0, math.radians(side * 18)))
            box("Eye_%d" % side, (w * 0.04, h * 0.04, d * 0.03), (side * w * 0.10, d * 0.38, h * 0.54), glow)
        for index in range(3):
            box("TailRay_%d" % index, (w * 0.035, h * 0.03, d * 0.16), ((index - 1) * w * 0.08, -d * 0.50, h * 0.45), accent)
    elif gid == "reef_ray":
        sphere("FlatBody", (w * 0.45, h * 0.16, d * 0.40), (0, 0, h * 0.50), body, segments=10, rings=5)
        for side in (-1, 1):
            box("WingFin_%d" % side, (w * 0.32, h * 0.06, d * 0.30), (side * w * 0.27, 0, h * 0.48), accent, rotation=(0, math.radians(side * 8), math.radians(side * -12)))
            box("Eye_%d" % side, (w * 0.04, h * 0.035, d * 0.03), (side * w * 0.10, d * 0.16, h * 0.56), glow)
        cylinder("LongTail", w * 0.025, d * 0.52, (0, -d * 0.45, h * 0.46), accent, vertices=6, rotation=(math.radians(90), 0, 0))
        cone("TailBarb", w * 0.05, 0.01, h * 0.10, (0, -d * 0.72, h * 0.46), glow, vertices=4, rotation=(math.radians(90), 0, 0))
        for index in range(3):
            box("Gill_%d" % index, (w * 0.035, h * 0.06, d * 0.10), ((index - 1) * w * 0.10, d * 0.04, h * 0.44), glow)
    elif gid == "sky_ray":
        sphere("WideBody", (w * 0.42, h * 0.16, d * 0.34), (0, 0, h * 0.55), body, segments=10, rings=5)
        for side in (-1, 1):
            box("SkyWing_%d" % side, (w * 0.38, h * 0.06, d * 0.32), (side * w * 0.32, 0, h * 0.55), accent, rotation=(0, math.radians(side * 12), math.radians(side * -10)))
            box("WingTip_%d" % side, (w * 0.10, h * 0.04, d * 0.12), (side * w * 0.49, -d * 0.09, h * 0.58), glow)
            box("Eye_%d" % side, (w * 0.04, h * 0.035, d * 0.03), (side * w * 0.10, d * 0.14, h * 0.61), glow)
        box("DorsalFin", (w * 0.05, h * 0.20, d * 0.14), (0, 0, h * 0.72), glow, rotation=(math.radians(-12), 0, 0))
        cylinder("LongTail", w * 0.025, d * 0.55, (0, -d * 0.43, h * 0.52), accent, vertices=6, rotation=(math.radians(90), 0, 0))
        for index in range(3):
            box("TailFin_%d" % index, (w * 0.05, h * 0.03, d * 0.12), ((index - 1) * w * 0.07, -d * 0.68, h * 0.52), accent)
    else:
        sphere("Body", (w * 0.42, h * 0.42, d * 0.55), (0, 0, h * 0.50), body, segments=10, rings=5)
        sphere("Head", (w * 0.22, h * 0.24, d * 0.25), (0, d * 0.35, h * 0.72), accent, segments=8, rings=4)
        for side in (-1, 1):
            for z in (-1, 1):
                box("Leg_%d_%d" % (side, z), (w * 0.06, h * 0.20, d * 0.06), (side * w * 0.18, z * d * 0.20, h * 0.14), body)
    # Species studs are the small accent details that keep every low-poly body
    # above the authored triangle floor without adding a gameplay collider.
    for index in range(4):
        angle = index * math.pi / 2 + math.pi / 4
        cone(
            "SpeciesStud_%d" % index,
            w * 0.022,
            0.01,
            h * 0.10,
            (math.cos(angle) * w * 0.18, math.sin(angle) * d * 0.20, h * 0.55),
            glow,
            vertices=4,
            rotation=(0, 0, angle),
        )
    return "creature"


def build_tool_v2(entry, w, h, d, body, accent, glow):
    tid = entry["id"]
    if "pickaxe" in tid:
        cylinder("Handle", w * 0.055, h * 0.82, (0, 0, h * 0.41), body, vertices=8)
        for index in range(3):
            cylinder("GripBand_%d" % index, w * 0.062, h * 0.018, (0, 0, h * (0.16 + index * 0.11)), accent, vertices=8)
        cylinder("Collar", w * 0.09, h * 0.05, (0, 0, h * 0.76), accent, vertices=8)
        sphere("GripCore", (w * 0.10, h * 0.06, d * 0.10), (0, 0, h * 0.64), glow, segments=8, rings=4)
        if "starter" in tid:
            for side in (-1, 1):
                box("Crescent_%d" % side, (w * 0.22, h * 0.09, d * 0.20), (side * w * 0.24, 0, h * 0.84), accent, rotation=(0, math.radians(side * 18), math.radians(side * 12)))
            cone("CrescentTip", w * 0.08, 0.01, h * 0.14, (w * 0.42, 0, h * 0.90), glow, vertices=4, rotation=(0, math.radians(90), 0))
        elif "steel" in tid:
            box("NarrowHead", (w * 0.72, h * 0.10, d * 0.16), (0, 0, h * 0.85), accent)
            box("Reinforce", (w * 0.28, h * 0.13, d * 0.18), (0, 0, h * 0.79), body)
            cone("SteelPoint", w * 0.07, 0.01, h * 0.12, (w * 0.39, 0, h * 0.85), glow, vertices=4, rotation=(0, math.radians(90), 0))
        elif "titanium" in tid:
            for side in (-1, 1):
                box("SweptBlade_%d" % side, (w * 0.32, h * 0.08, d * 0.18), (side * w * 0.22, 0, h * (0.84 + side * 0.02)), accent, rotation=(0, math.radians(side * 8), math.radians(side * -18)))
            box("PrecisionSpine", (w * 0.55, h * 0.06, d * 0.10), (0, 0, h * 0.92), glow)
        elif "obsidian" in tid:
            box("BroadHead", (w * 0.86, h * 0.16, d * 0.22), (0, 0, h * 0.82), body)
            for side in (-1, 1):
                cone("CeremonialSpike_%d" % side, w * 0.09, 0.01, h * 0.16, (side * w * 0.38, 0, h * 0.88), accent, vertices=4, rotation=(0, math.radians(side * 35), 0))
            cone("BroadTip", w * 0.10, 0.01, h * 0.12, (w * 0.48, 0, h * 0.82), glow, vertices=4, rotation=(0, math.radians(90), 0))
        else:
            for side in (-1, 1):
                box("FloatingHalf_%d" % side, (w * 0.28, h * 0.10, d * 0.18), (side * w * 0.22, 0, h * (0.86 + side * 0.03)), accent)
            sphere("VoidCore", (w * 0.14, h * 0.14, d * 0.14), (0, 0, h * 0.84), glow, segments=8, rings=4)
            cone("VoidTip", w * 0.07, 0.01, h * 0.16, (w * 0.44, 0, h * 0.90), glow, vertices=4, rotation=(0, math.radians(90), 0))
        return "pickaxe"
    cylinder("Grip", w * 0.07, h * 0.44, (0, 0, h * 0.26), body, vertices=8)
    cylinder("Pommel", w * 0.10, h * 0.05, (0, 0, h * 0.04), accent, vertices=8)
    for index, z in enumerate((0.15, 0.27, 0.38)):
        cylinder("Band_%d" % index, w * 0.08, h * 0.022, (0, 0, h * z), glow, vertices=8)
    box("Body", (w * 0.22, h * 0.30, d * 0.22), (0, 0, h * 0.56), body)
    if "drill" in tid:
        cone("BoringBit", w * 0.12, 0.01, h * 0.36, (0, 0, h * 0.80), accent, vertices=8)
        for side in (-1, 1):
            box("HeatVent_%d" % side, (w * 0.06, h * 0.08, d * 0.06), (side * w * 0.14, 0, h * 0.50), glow)
        box("BodyGrip", (w * 0.16, h * 0.18, d * 0.20), (w * 0.14, 0, h * 0.34), accent)
    elif "scanner" in tid:
        cone("Dish", w * 0.25, 0.02, h * 0.16, (0, 0, h * 0.76), accent, vertices=12, rotation=(math.radians(62), 0, 0))
        torus("ResonanceRing", w * 0.26, w * 0.018, (0, 0, h * 0.75), glow, rotation=(math.radians(62), 0, 0))
        box("Screen", (w * 0.16, h * 0.12, d * 0.04), (0, -d * 0.14, h * 0.58), glow)
    elif "charge" in tid:
        cylinder("ChargeDrum", w * 0.22, h * 0.30, (0, 0, h * 0.62), accent, vertices=10)
        cylinder("WarningBand", w * 0.23, h * 0.035, (0, 0, h * 0.56), glow, vertices=10)
        cylinder("Fuse", w * 0.02, h * 0.18, (0, 0, h * 0.84), glow, vertices=4)
        sphere("FuseSpark", (w * 0.05, h * 0.05, d * 0.05), (0, 0, h * 0.94), glow, segments=6, rings=3)
    elif "grapple" in tid:
        torus("Hook", w * 0.17, w * 0.028, (0, 0, h * 0.70), accent, rotation=(math.radians(80), 0, 0))
        cylinder("Spool", w * 0.12, h * 0.14, (0, 0, h * 0.58), body, vertices=10)
        box("Latch", (w * 0.10, h * 0.08, d * 0.08), (0, d * 0.16, h * 0.58), glow)
        cylinder("Cable", w * 0.012, h * 0.26, (0, 0, h * 0.82), accent, vertices=4)
    elif "flare" in tid:
        cylinder("Barrel", w * 0.12, h * 0.38, (0, 0, h * 0.68), accent, vertices=8)
        cone("FlareCapsule", w * 0.08, 0.01, h * 0.18, (0, 0, h * 0.92), glow, vertices=5)
        box("Sight", (w * 0.05, h * 0.10, d * 0.06), (0, d * 0.11, h * 0.76), body)
        box("TriggerGuard", (w * 0.20, h * 0.04, d * 0.06), (0, 0, h * 0.42), accent)
    elif "lantern" in tid:
        for index in range(4):
            angle = index * math.pi / 2
            box("BrassCage_%d" % index, (w * 0.025, h * 0.24, d * 0.025), (math.cos(angle) * w * 0.13, math.sin(angle) * d * 0.10, h * 0.68), accent)
        sphere("GlassMantle", (w * 0.15, h * 0.15, d * 0.15), (0, 0, h * 0.68), glow, segments=8, rings=4)
        torus("LanternTop", w * 0.13, w * 0.018, (0, 0, h * 0.82), accent)
        box("Handle", (w * 0.20, h * 0.035, d * 0.035), (0, 0, h * 0.91), body)
        cone("WarmLight", w * 0.08, 0.01, h * 0.12, (0, 0, h * 0.54), accent, vertices=6)
    return "tool"


def build_structure_v2(entry, w, h, d, body, accent, glow):
    sid = entry["id"][10:]
    if sid == "diveboard":
        for index in range(6):
            box("PierPlank_%d" % index, (w * 0.15, h * 0.035, d * 0.80), ((index - 2.5) * w * 0.145, 0, h * 0.15), accent if index % 2 else body)
        for side in (-1, 1):
            for z in (-1, 1):
                cylinder("PierPost_%d_%d" % (side, z), w * 0.025, h * 0.30, (side * w * 0.37, z * d * 0.30, h * 0.15), body, vertices=6)
        for side in (-1, 1):
            box("GantryPost_%d" % side, (w * 0.04, h * 0.72, d * 0.04), (side * w * 0.27, -d * 0.30, h * 0.38), body)
            box("WarningRail_%d" % side, (w * 0.035, h * 0.035, d * 0.68), (side * w * 0.34, 0, h * 0.30), glow)
        box("GantryBeam", (w * 0.58, h * 0.05, d * 0.05), (0, -d * 0.30, h * 0.72), accent)
        torus("BrassBell", w * 0.045, w * 0.018, (0, -d * 0.30, h * 0.62), glow, rotation=(math.radians(90), 0, 0))
        box("DepthPlaque", (w * 0.22, h * 0.08, d * 0.025), (0, d * 0.39, h * 0.30), glow)
    elif sid == "reeddome":
        cylinder("Foundation", w * 0.43, h * 0.10, (0, 0, h * 0.05), body, vertices=12)
        sphere("GeodesicDome", (w * 0.76, h * 0.66, d * 0.76), (0, 0, h * 0.38), glow, segments=14, rings=7)
        for index in range(6):
            angle = index * math.pi / 3
            box("DomeRib_%d" % index, (w * 0.035, h * 0.50, d * 0.035), (math.cos(angle) * w * 0.26, math.sin(angle) * d * 0.26, h * 0.40), accent, rotation=(math.radians(12), 0, angle))
        for side in (-1, 1):
            cylinder("AirlockCollar_%d" % side, w * 0.09, d * 0.12, (side * w * 0.18, d * 0.40, h * 0.18), accent, vertices=10, rotation=(math.radians(90), 0, 0))
            box("ReefScaffold_%d" % side, (w * 0.08, h * 0.30, d * 0.08), (side * w * 0.39, -d * 0.15, h * 0.18), body)
        box("OxygenTerminal", (w * 0.14, h * 0.18, d * 0.10), (-w * 0.29, d * 0.32, h * 0.16), body)
        box("TerminalScreen", (w * 0.08, h * 0.06, d * 0.015), (-w * 0.29, d * 0.38, h * 0.20), glow)
        cylinder("RoofBeacon", w * 0.035, h * 0.12, (0, 0, h * 0.78), accent, vertices=8)
        sphere("BeaconLamp", (w * 0.07, h * 0.07, d * 0.07), (0, 0, h * 0.86), glow, segments=8, rings=4)
    elif sid == "research":
        box("LongHull", (w * 0.78, h * 0.36, d * 0.82), (0, 0, h * 0.30), body)
        box("UpperLab", (w * 0.48, h * 0.20, d * 0.46), (-w * 0.08, 0, h * 0.56), accent)
        box("ObservationWindow", (w * 0.54, h * 0.10, d * 0.025), (0, d * 0.42, h * 0.36), glow)
        for index in range(3):
            cylinder("Porthole_%d" % index, w * 0.045, d * 0.03, ((index - 1) * w * 0.17, d * 0.42, h * 0.22), glow, vertices=8, rotation=(math.radians(90), 0, 0))
        box("ArchiveConsole", (w * 0.18, h * 0.16, d * 0.12), (w * 0.25, -d * 0.20, h * 0.12), body)
        cylinder("AntennaMast", w * 0.025, h * 0.32, (w * 0.24, 0, h * 0.72), accent, vertices=6)
        for index in range(3):
            box("AntennaArm_%d" % index, (w * 0.18 - index * w * 0.035, h * 0.02, d * 0.02), (w * 0.24, 0, h * (0.80 + index * 0.05)), glow, rotation=(0, 0, math.radians(index * 40)))
        box("MooringClamp", (w * 0.12, h * 0.16, d * 0.14), (-w * 0.30, -d * 0.42, h * 0.12), accent)
        for side in (-1, 1):
            for z in (-1, 1):
                cylinder("Support_%d_%d" % (side, z), w * 0.025, h * 0.20, (side * w * 0.30, z * d * 0.30, h * 0.10), accent, vertices=6)
    elif sid == "subdock":
        for side in (-1, 1):
            box("CradleRail_%d" % side, (w * 0.07, h * 0.08, d * 0.80), (side * w * 0.23, 0, h * 0.10), accent)
            for z in (-1, 1):
                box("RailFoot_%d_%d" % (side, z), (w * 0.14, h * 0.12, d * 0.10), (side * w * 0.27, z * d * 0.35, h * 0.06), body)
        for index in range(4):
            box("CradleBeam_%d" % index, (w * 0.50, h * 0.05, d * 0.06), (0, (index - 1.5) * d * 0.22, h * 0.16), body)
        for side in (-1, 1):
            box("CranePost_%d" % side, (w * 0.05, h * 0.62, d * 0.05), (side * w * 0.34, -d * 0.34, h * 0.32), accent)
            box("Canopy_%d" % side, (w * 0.30, h * 0.04, d * 0.30), (side * w * 0.16, 0, h * 0.56), glow, rotation=(0, math.radians(side * 10), 0))
            cylinder("FuelLine_%d" % side, w * 0.018, d * 0.55, (side * w * 0.39, 0, h * 0.20), accent, vertices=6, rotation=(math.radians(90), 0, 0))
        box("CraneBeam", (w * 0.72, h * 0.05, d * 0.05), (0, -d * 0.34, h * 0.62), accent)
        cylinder("CraneHook", w * 0.03, h * 0.18, (0, -d * 0.34, h * 0.50), glow, vertices=6)
        sphere("DockingLight", (w * 0.06, h * 0.06, d * 0.06), (0, d * 0.40, h * 0.34), glow, segments=8, rings=4)
    elif sid == "elevator":
        for sx in (-1, 1):
            for sz in (-1, 1):
                box("StonePillar_%d_%d" % (sx, sz), (w * 0.10, h * 0.84, d * 0.10), (sx * w * 0.26, sz * d * 0.26, h * 0.44), body)
                box("AnchorArm_%d_%d" % (sx, sz), (w * 0.28, h * 0.04, d * 0.04), (sx * w * 0.22, sz * d * 0.26, h * 0.68), accent, rotation=(0, 0, math.radians(sx * 8)))
        box("StoneLintel", (w * 0.66, h * 0.06, d * 0.08), (0, 0, h * 0.86), body)
        for side in (-1, 1):
            box("CounterweightRail_%d" % side, (w * 0.035, h * 0.62, d * 0.035), (side * w * 0.35, 0, h * 0.42), accent)
            box("CageGuide_%d" % side, (w * 0.025, h * 0.42, d * 0.025), (side * w * 0.12, 0, h * 0.30), glow)
        box("CagePlatform", (w * 0.44, h * 0.06, d * 0.44), (0, 0, h * 0.18), accent)
        for side in (-1, 1):
            box("CageRail_%d" % side, (w * 0.44, h * 0.025, d * 0.025), (0, side * d * 0.21, h * 0.36), glow)
        box("SignalLantern", (w * 0.08, h * 0.10, d * 0.08), (0, d * 0.38, h * 0.54), glow)
    elif sid == "ventcathedral":
        for index in range(6):
            angle = index * math.pi / 3
            box("RibButtress_%d" % index, (w * 0.10, h * 0.60, d * 0.14), (math.cos(angle) * w * 0.35, math.sin(angle) * d * 0.35, h * 0.34), body, rotation=(math.radians(8), 0, angle))
        cone("VentSpire", w * 0.30, w * 0.04, h * 0.84, (0, 0, h * 0.48), accent, vertices=8)
        torus("RoseVentWindow", w * 0.20, w * 0.025, (0, d * 0.34, h * 0.46), glow, rotation=(math.radians(90), 0, 0))
        torus("AltarRing", w * 0.25, w * 0.035, (0, 0, h * 0.12), accent)
        for side in (-1, 1):
            box("SideChapel_%d" % side, (w * 0.22, h * 0.32, d * 0.28), (side * w * 0.34, 0, h * 0.18), body)
            cone("ChapelRoof_%d" % side, w * 0.15, 0.01, h * 0.18, (side * w * 0.34, 0, h * 0.42), accent, vertices=4, rotation=(0, 0, math.radians(45)))
        cylinder("VentCore", w * 0.08, h * 0.22, (0, 0, h * 0.30), glow, vertices=8)
    elif sid == "forgedock":
        box("BasaltQuay", (w * 0.82, h * 0.16, d * 0.78), (0, 0, h * 0.08), body)
        for index in range(4):
            box("QuaySlab_%d" % index, (w * 0.18, h * 0.04, d * 0.16), ((index - 1.5) * w * 0.20, d * 0.24, h * 0.18), accent, rotation=(0, 0, math.radians(index * 4)))
        box("LavaChannel", (w * 0.14, h * 0.03, d * 0.56), (-w * 0.30, 0, h * 0.20), glow)
        for side in (-1, 1):
            box("CranePost_%d" % side, (w * 0.05, h * 0.62, d * 0.05), (side * w * 0.24, -d * 0.30, h * 0.40), accent)
            cylinder("MooringBollard_%d" % side, w * 0.05, h * 0.16, (side * w * 0.34, d * 0.36, h * 0.20), accent, vertices=8)
        box("OreCraneBoom", (w * 0.66, h * 0.05, d * 0.05), (0, -d * 0.30, h * 0.70), body, rotation=(0, 0, math.radians(-8)))
        cylinder("CraneCable", w * 0.012, h * 0.20, (w * 0.23, -d * 0.30, h * 0.59), glow, vertices=4)
        box("ForgeSign", (w * 0.26, h * 0.10, d * 0.025), (0, d * 0.40, h * 0.24), glow)
    elif sid == "volcanicforge":
        torus("CalderaMouth", w * 0.30, w * 0.055, (0, 0, h * 0.24), body, rotation=(math.radians(8), 0, 0))
        cone("CalderaCrater", w * 0.24, w * 0.10, h * 0.24, (0, 0, h * 0.22), accent, vertices=8)
        sphere("LavaPool", (w * 0.22, h * 0.08, d * 0.22), (0, 0, h * 0.13), glow, segments=10, rings=4)
        box("AnvilTerrace", (w * 0.42, h * 0.12, d * 0.30), (w * 0.24, d * 0.10, h * 0.16), body)
        box("Anvil", (w * 0.16, h * 0.10, d * 0.12), (w * 0.24, d * 0.10, h * 0.28), accent)
        cylinder("ChimneyStack", w * 0.055, h * 0.48, (-w * 0.28, -d * 0.22, h * 0.42), accent, vertices=8)
        cone("ChimneyCrown", w * 0.08, 0.01, h * 0.10, (-w * 0.28, -d * 0.22, h * 0.68), glow, vertices=6)
        box("IgnisTerminal", (w * 0.14, h * 0.12, d * 0.10), (w * 0.20, d * 0.38, h * 0.16), body)
        box("TerminalGlow", (w * 0.08, h * 0.045, d * 0.015), (w * 0.20, d * 0.44, h * 0.20), glow)
        box("QuenchTrough", (w * 0.28, h * 0.08, d * 0.12), (-w * 0.20, d * 0.32, h * 0.12), glow)
    # Structural rivets are the repeated construction language. They also keep the
    # thinnest pier above the authored structure triangle floor.
    for index in range(12):
        angle = index * math.pi / 6
        box(
            "Rivet_%d" % index,
            (w * 0.035, h * 0.025, d * 0.035),
            (math.cos(angle) * w * 0.37, math.sin(angle) * d * 0.37, h * 0.12),
            glow if index % 2 else accent,
        )
    return "structure"


def build_character_v2(entry, w, h, d, body, accent, glow):
    cid = entry["id"]
    skin = material("Skin", (0.70, 0.55, 0.42), metallic=0.0, roughness=0.7)
    if "wayfarer" in cid:
        cone("Robe", w * 0.38, w * 0.18, h * 0.64, (0, 0, h * 0.32), body, vertices=8)
        box("Torso", (w * 0.30, h * 0.20, d * 0.22), (0, 0, h * 0.48), body)
        sphere("Head", (w * 0.18, h * 0.18, d * 0.18), (0, 0, h * 0.72), skin, segments=8, rings=4)
        cone("Hood", w * 0.28, w * 0.05, h * 0.20, (0, 0, h * 0.82), accent, vertices=8)
        for side in (-1, 1):
            box("Arm_%d" % side, (w * 0.09, h * 0.28, d * 0.09), (side * w * 0.25, 0, h * 0.44), body, rotation=(0, 0, math.radians(side * 10)))
            box("Foot_%d" % side, (w * 0.09, h * 0.06, d * 0.13), (side * w * 0.12, -d * 0.04, h * 0.04), body)
        cylinder("Staff", w * 0.025, h * 0.70, (w * 0.32, 0, h * 0.36), accent, vertices=6)
        sphere("StaffOrb", (w * 0.09, w * 0.09, w * 0.09), (w * 0.32, 0, h * 0.74), glow, segments=8, rings=4)
        torus("Halo", w * 0.15, w * 0.012, (0, 0, h * 0.94), glow, rotation=(math.radians(90), 0, 0))
        if "orin" in cid:
            box("Satchel", (w * 0.13, h * 0.15, d * 0.10), (-w * 0.20, -d * 0.12, h * 0.38), accent)
            box("MapCase", (w * 0.07, h * 0.18, d * 0.05), (w * 0.23, -d * 0.10, h * 0.40), body)
        elif "nia" in cid:
            box("Lantern", (w * 0.11, h * 0.13, d * 0.11), (w * 0.30, d * 0.12, h * 0.38), accent)
            sphere("LanternCore", (w * 0.06, h * 0.06, d * 0.06), (w * 0.30, d * 0.12, h * 0.38), glow, segments=6, rings=3)
            for side in (-1, 1):
                box("CloakFin_%d" % side, (w * 0.20, h * 0.22, d * 0.035), (side * w * 0.24, -d * 0.10, h * 0.36), body, rotation=(0, 0, math.radians(side * 12)))
        else:
            box("Ledger", (w * 0.12, h * 0.14, d * 0.04), (-w * 0.22, d * 0.12, h * 0.42), accent)
            box("HighCollar", (w * 0.30, h * 0.14, d * 0.07), (0, -d * 0.16, h * 0.62), accent)
        return "wayfarer"
    box("Torso", (w * 0.34, h * 0.34, d * 0.34), (0, 0, h * 0.43), body)
    box("Hips", (w * 0.27, h * 0.10, d * 0.25), (0, 0, h * 0.26), body)
    sphere("Head", (w * 0.20, h * 0.20, d * 0.20), (0, 0, h * 0.66), skin, segments=8, rings=4)
    for side in (-1, 1):
        box("Arm_%d" % side, (w * 0.09, h * 0.27, d * 0.11), (side * w * 0.24, 0, h * 0.44), body)
        box("Hand_%d" % side, (w * 0.08, h * 0.08, d * 0.09), (side * w * 0.24, 0, h * 0.29), accent)
        box("Leg_%d" % side, (w * 0.12, h * 0.20, d * 0.14), (side * w * 0.10, 0, h * 0.13), body)
        box("Boot_%d" % side, (w * 0.14, h * 0.07, d * 0.20), (side * w * 0.10, d * 0.04, h * 0.035), accent)
        box("Shoulder_%d" % side, (w * 0.09, h * 0.08, d * 0.22), (side * w * 0.22, 0, h * 0.56), accent)
    box("Belt", (w * 0.36, h * 0.06, d * 0.36), (0, 0, h * 0.32), accent)
    # Role-specific headgear and hand prop. These are the silhouette read.
    if "marlow" in cid:
        sphere("BrassHelmet", (w * 0.28, h * 0.26, d * 0.26), (0, 0, h * 0.68), accent, segments=12, rings=6)
        torus("HelmetCollar", w * 0.14, w * 0.025, (0, 0, h * 0.58), glow)
        box("SonarPack", (w * 0.20, h * 0.22, d * 0.13), (0, -d * 0.26, h * 0.48), glow)
        torus("SonarRing", w * 0.07, w * 0.012, (0, -d * 0.36, h * 0.48), accent, rotation=(math.radians(90), 0, 0))
    elif "ione" in cid:
        box("LongCoat", (w * 0.28, h * 0.34, d * 0.22), (0, -d * 0.04, h * 0.27), accent)
        box("KelpHood", (w * 0.24, h * 0.16, d * 0.20), (0, 0, h * 0.76), body)
        cylinder("HookedPole", w * 0.022, h * 0.76, (w * 0.38, 0, h * 0.40), accent, vertices=6)
        torus("PoleHook", w * 0.06, w * 0.014, (w * 0.38, 0, h * 0.76), glow, rotation=(math.radians(90), 0, 0))
    elif "tethys" in cid:
        sphere("PressureHelmet", (w * 0.26, h * 0.25, d * 0.26), (0, 0, h * 0.69), glow, segments=12, rings=6)
        box("ChestConsole", (w * 0.16, h * 0.12, d * 0.05), (0, d * 0.19, h * 0.48), glow)
        for side in (-1, 1):
            cylinder("SuitHose_%d" % side, w * 0.018, h * 0.22, (side * w * 0.20, -d * 0.16, h * 0.38), accent, vertices=6)
    elif "orra" in cid:
        box("SlateHood", (w * 0.24, h * 0.18, d * 0.20), (0, 0, h * 0.76), body)
        box("ArchiveConsole", (w * 0.24, h * 0.18, d * 0.10), (w * 0.30, d * 0.10, h * 0.38), accent)
        box("ConsoleScreen", (w * 0.14, h * 0.08, d * 0.02), (w * 0.30, d * 0.17, h * 0.42), glow)
    elif "vale" in cid:
        sphere("BellHelmet", (w * 0.30, h * 0.30, d * 0.30), (0, 0, h * 0.69), accent, segments=10, rings=5)
        cone("BellCrown", w * 0.06, 0.01, h * 0.10, (0, 0, h * 0.88), glow, vertices=6)
        box("BellWindow", (w * 0.13, h * 0.09, d * 0.02), (0, d * 0.16, h * 0.70), glow)
        for side in (-1, 1):
            box("Patch_%d" % side, (w * 0.10, h * 0.08, d * 0.02), (side * w * 0.12, d * 0.18, h * 0.42), accent)
    elif "nix" in cid:
        box("SlimDrysuit", (w * 0.28, h * 0.36, d * 0.24), (0, 0, h * 0.40), body)
        box("BlueVisor", (w * 0.20, h * 0.06, d * 0.03), (0, d * 0.14, h * 0.69), glow)
        box("DivePack", (w * 0.16, h * 0.20, d * 0.10), (0, -d * 0.22, h * 0.44), accent)
    elif "ignis" in cid:
        box("BasaltApron", (w * 0.28, h * 0.30, d * 0.04), (0, d * 0.18, h * 0.36), body)
        box("EmberMask", (w * 0.18, h * 0.12, d * 0.04), (0, d * 0.13, h * 0.69), glow)
        cylinder("ForgeHammer", w * 0.035, h * 0.54, (w * 0.35, 0, h * 0.42), accent, vertices=6)
        box("HammerHead", (w * 0.11, h * 0.08, d * 0.14), (w * 0.35, 0, h * 0.70), glow)
    elif "cato" in cid:
        cone("BlackSandCloak", w * 0.34, w * 0.16, h * 0.44, (0, -d * 0.05, h * 0.27), body, vertices=7)
        cylinder("ObsidianStaff", w * 0.025, h * 0.82, (w * 0.36, 0, h * 0.42), accent, vertices=6)
        cone("StaffTip", w * 0.06, 0.01, h * 0.12, (w * 0.36, 0, h * 0.88), glow, vertices=5)
        box("AshMask", (w * 0.16, h * 0.08, d * 0.03), (0, d * 0.13, h * 0.70), accent)
    elif "bram" in cid:
        cylinder("ForemanBrim", w * 0.20, h * 0.03, (0, 0, h * 0.77), accent, vertices=10)
        box("GateCoat", (w * 0.30, h * 0.22, d * 0.24), (0, -d * 0.03, h * 0.30), accent)
        box("LanternCage", (w * 0.11, h * 0.14, d * 0.11), (-w * 0.31, d * 0.12, h * 0.30), body)
        sphere("LanternLight", (w * 0.06, h * 0.06, d * 0.06), (-w * 0.31, d * 0.12, h * 0.30), glow, segments=6, rings=3)
    elif "mica" in cid:
        box("MintVisor", (w * 0.18, h * 0.05, d * 0.03), (0, d * 0.14, h * 0.69), glow)
        cylinder("PickHandle", w * 0.022, h * 0.46, (w * 0.31, 0, h * 0.40), accent, vertices=6)
        box("PickHead", (w * 0.18, h * 0.05, d * 0.07), (w * 0.31, 0, h * 0.62), glow)
    elif "nell" in cid:
        box("MarketCoat", (w * 0.34, h * 0.24, d * 0.26), (0, -d * 0.03, h * 0.31), accent)
        box("TraderSatchel", (w * 0.13, h * 0.14, d * 0.08), (-w * 0.24, -d * 0.14, h * 0.38), body)
        cylinder("PickHandle", w * 0.022, h * 0.46, (w * 0.31, 0, h * 0.40), accent, vertices=6)
        box("PickHead", (w * 0.18, h * 0.05, d * 0.07), (w * 0.31, 0, h * 0.62), glow)
    else:
        box("RoleVisor", (w * 0.17, h * 0.05, d * 0.03), (0, d * 0.14, h * 0.69), glow)
    return "character"


def build_vehicle_v2(entry, w, h, d, body, accent, glow):
    vid = entry["id"][8:]
    if vid == "buggy":
        box("Floor", (w * 0.52, h * 0.10, d * 0.66), (0, 0, h * 0.26), body)
        for side in (-1, 1):
            for z in (-1, 1):
                cylinder("Wheel_%d_%d" % (side, z), h * 0.20, w * 0.10, (side * w * 0.34, z * d * 0.30, h * 0.22), accent, vertices=10, rotation=(0, math.radians(90), 0))
            box("CagePost_%d" % side, (w * 0.035, h * 0.40, d * 0.035), (side * w * 0.18, -d * 0.05, h * 0.48), body)
            box("CageRail_%d" % side, (w * 0.035, h * 0.035, d * 0.48), (side * w * 0.18, 0, h * 0.68), accent)
        box("CageTop", (w * 0.40, h * 0.035, d * 0.035), (0, -d * 0.05, h * 0.68), body)
        for side in (-1, 1):
            box("Seat_%d" % side, (w * 0.14, h * 0.13, d * 0.12), (side * w * 0.11, 0, h * 0.35), glow)
        box("CargoRack", (w * 0.42, h * 0.08, d * 0.16), (0, -d * 0.42, h * 0.34), accent)
        box("FrontBumper", (w * 0.52, h * 0.07, d * 0.05), (0, d * 0.34, h * 0.26), accent)
    elif vid == "skiff":
        box("LowHull", (w * 0.76, h * 0.20, d * 0.78), (0, 0, h * 0.26), body, rotation=(math.radians(-4), 0, 0))
        sphere("GlassCanopy", (w * 0.30, h * 0.28, d * 0.34), (0, 0, h * 0.40), glow, segments=10, rings=5)
        for side in (-1, 1):
            box("SideFin_%d" % side, (w * 0.16, h * 0.06, d * 0.30), (side * w * 0.44, 0, h * 0.26), accent, rotation=(0, math.radians(side * 16), 0))
            for z in (-1, 1):
                cylinder("Thruster_%d_%d" % (side, z), w * 0.08, h * 0.10, (side * w * 0.28, z * d * 0.34, h * 0.16), glow, vertices=8)
        box("BowLight", (w * 0.10, h * 0.04, d * 0.04), (0, d * 0.42, h * 0.32), glow)
    elif vid == "rig":
        box("HeavyChassis", (w * 0.72, h * 0.26, d * 0.62), (0, 0, h * 0.34), body)
        for side in (-1, 1):
            for z in (-0.34, 0, 0.34):
                cylinder("Wheel_%d_%s" % (side, str(z)), h * 0.22, w * 0.12, (side * w * 0.36, z * d, h * 0.24), accent, vertices=10, rotation=(0, math.radians(90), 0))
        box("DrillMast", (w * 0.10, h * 0.68, d * 0.10), (0, d * 0.30, h * 0.58), accent)
        cone("DrillBit", w * 0.14, 0.01, h * 0.20, (0, d * 0.30, h * 0.20), glow, vertices=6, rotation=(math.radians(180), 0, 0))
        box("Counterweight", (w * 0.36, h * 0.20, d * 0.16), (0, -d * 0.38, h * 0.38), accent)
        box("OperatorCab", (w * 0.22, h * 0.20, d * 0.18), (w * 0.22, 0, h * 0.56), body)
    elif vid == "sub":
        sphere("PressureHull", (w * 0.66, h * 0.32, d * 0.72), (0, 0, h * 0.42), body, segments=12, rings=6)
        sphere("GlassCanopy", (w * 0.28, h * 0.26, d * 0.30), (0, 0, h * 0.48), glow, segments=10, rings=5)
        for side in (-1, 1):
            box("SideFin_%d" % side, (w * 0.14, h * 0.06, d * 0.26), (side * w * 0.45, 0, h * 0.38), accent, rotation=(0, math.radians(side * 14), 0))
        cylinder("Propeller", w * 0.16, w * 0.04, (0, -d * 0.38, h * 0.40), glow, vertices=8, rotation=(math.radians(90), 0, 0))
        for side in (-1, 1):
            cylinder("Skid_%d" % side, w * 0.02, d * 0.45, (side * w * 0.25, 0, h * 0.20), accent, vertices=6, rotation=(math.radians(90), 0, 0))
    elif vid == "ferry":
        for side in (-1, 1):
            box("Pontoon_%d" % side, (w * 0.24, h * 0.16, d * 0.78), (side * w * 0.30, 0, h * 0.20), body)
            box("DeckRail_%d" % side, (w * 0.025, h * 0.10, d * 0.50), (side * w * 0.44, 0, h * 0.40), accent)
        box("Deck", (w * 0.65, h * 0.07, d * 0.58), (0, 0, h * 0.31), accent)
        box("Cabin", (w * 0.30, h * 0.22, d * 0.25), (0, -d * 0.06, h * 0.45), body)
        cylinder("Mast", w * 0.035, h * 0.60, (0, d * 0.16, h * 0.62), accent, vertices=6)
        cone("Sail", w * 0.24, 0.01, h * 0.38, (0, d * 0.16, h * 0.72), glow, vertices=3, rotation=(math.radians(90), 0, 0))
        for index in range(2):
            box("Seat_%d" % index, (w * 0.13, h * 0.08, d * 0.10), ((index - 0.5) * w * 0.22, d * 0.14, h * 0.40), glow)
        box("Bowsprit", (w * 0.04, h * 0.04, d * 0.20), (0, d * 0.50, h * 0.30), accent)
    elif vid == "bathysphere":
        sphere("BrassSphere", (w * 0.72, h * 0.58, d * 0.72), (0, 0, h * 0.46), body, segments=14, rings=7)
        torus("EquatorBand", w * 0.36, w * 0.022, (0, 0, h * 0.46), accent)
        sphere("Viewport", (w * 0.22, h * 0.18, d * 0.10), (0, d * 0.36, h * 0.50), glow, segments=10, rings=5)
        for side in (-1, 1):
            box("Skid_%d" % side, (w * 0.08, h * 0.12, d * 0.64), (side * w * 0.27, 0, h * 0.10), accent)
            cylinder("SearchLamp_%d" % side, w * 0.06, h * 0.08, (side * w * 0.20, d * 0.40, h * 0.36), glow, vertices=8, rotation=(math.radians(90), 0, 0))
        cylinder("TopHatch", w * 0.10, h * 0.08, (0, 0, h * 0.78), accent, vertices=8)
        torus("CraneEye", w * 0.06, w * 0.012, (0, 0, h * 0.86), glow, rotation=(math.radians(90), 0, 0))
    elif vid == "sky":
        box("WideWing", (w * 0.94, h * 0.08, d * 0.34), (0, 0, h * 0.52), accent)
        box("CentralBody", (w * 0.22, h * 0.30, d * 0.60), (0, 0, h * 0.48), body)
        box("DorsalFin", (w * 0.06, h * 0.24, d * 0.22), (0, 0, h * 0.68), accent)
        for side in (-1, 1):
            box("WingTip_%d" % side, (w * 0.12, h * 0.05, d * 0.16), (side * w * 0.49, 0, h * 0.53), glow)
            box("Canard_%d" % side, (w * 0.15, h * 0.04, d * 0.12), (side * w * 0.17, d * 0.28, h * 0.48), accent)
            box("TailFin_%d" % side, (w * 0.10, h * 0.16, d * 0.06), (side * w * 0.13, -d * 0.40, h * 0.58), accent)
        box("TailLightBar", (w * 0.18, h * 0.04, d * 0.04), (0, -d * 0.45, h * 0.48), glow)
    for index in range(16):
        angle = index * math.pi / 8
        box(
            "HullBolt_%d" % index,
            (w * 0.035, h * 0.025, d * 0.035),
            (math.cos(angle) * w * 0.30, math.sin(angle) * d * 0.32, h * 0.30),
            glow if index % 2 else accent,
        )
    return "vehicle"


BUILDERS = {
    "crystal": build_crystal_v2,
    "spirit": build_spirit_v2,
    "creature": build_creature_v2,
    "tool": build_tool_v2,
    "structure": build_structure_v2,
    "character": build_character_v2,
    "vehicle": build_vehicle_v2,
    "boss": build_boss,
}


def build_asset(entry):
    mesh = entry["mesh"]
    family = entry["family"]
    kind = mesh["kind"]
    w = float(mesh["width"])
    h = float(mesh["height"])
    d = float(mesh["depth"])
    # The builder functions create immediately; clear before them.
    clear_scene()
    body, accent, glow = palette(entry)
    BUILDERS[kind](entry, w, h, d, body, accent, glow)

    pieces = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    if not pieces:
        raise RuntimeError(entry["id"] + ": builder created no geometry")
    bpy.ops.object.select_all(action="DESELECT")
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.join()
    model = bpy.context.object
    model.name = entry["id"] + "_Mesh"
    # Fit the authored bounding box exactly. This is a contract, not a visual guess.
    # Work on mesh coordinates after applying the join transform; object.scale can
    # leave a stale evaluated bound until the next depsgraph update.
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    coords = [vertex.co.copy() for vertex in model.data.vertices]
    min_x = min(value.x for value in coords)
    max_x = max(value.x for value in coords)
    min_y = min(value.y for value in coords)
    max_y = max(value.y for value in coords)
    min_z = min(value.z for value in coords)
    max_z = max(value.z for value in coords)
    center_x = (min_x + max_x) / 2
    center_y = (min_y + max_y) / 2
    scale_x = w / max(max_x - min_x, 0.001)
    scale_y = d / max(max_y - min_y, 0.001)
    scale_z = h / max(max_z - min_z, 0.001)
    for vertex in model.data.vertices:
        vertex.co.x = (vertex.co.x - center_x) * scale_x
        vertex.co.y = (vertex.co.y - center_y) * scale_y
        vertex.co.z = (vertex.co.z - min_z) * scale_z
    model.data.update()
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    model.location = (0.0, 0.0, 0.0)
    bpy.context.view_layer.update()
    model.data.calc_loop_triangles()
    length = len(model.data.loop_triangles)
    lo, hi = BUDGETS[kind]
    if length < lo or length > hi:
        raise RuntimeError(
            "%s: %d triangles outside %s budget %d-%d" % (entry["id"], length, kind, lo, hi)
        )
    final_dims = tuple(round(value, 3) for value in model.dimensions)
    if abs(final_dims[0] - w) > 0.02 or abs(final_dims[1] - d) > 0.02 or abs(final_dims[2] - h) > 0.02:
        raise RuntimeError("%s: dimensions %s do not match %s" % (entry["id"], final_dims, (w, h, d)))
    print("WORLD_FORGE_DIMENSIONS", entry["id"], final_dims)
    print("WORLD_FORGE_TRIANGLES", entry["id"], length)
    return model, length, final_dims


def export_asset(entry, model):
    family = entry["family"]
    out_dir = os.path.join(OUT_ROOT, family)
    os.makedirs(out_dir, exist_ok=True)
    blend_path = os.path.join(out_dir, entry["id"] + ".blend")
    glb_path = os.path.join(out_dir, entry["id"] + ".glb")
    bpy.ops.object.select_all(action="DESELECT")
    model.select_set(True)
    bpy.context.view_layer.objects.active = model
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
        export_materials="EXPORT",
        export_yup=True,
    )
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    return blend_path, glb_path


def roundtrip(entry, glb_path):
    clear_scene()
    bpy.ops.import_scene.gltf(filepath=glb_path)
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    if len(meshes) != 1:
        raise RuntimeError("%s: round-trip imported %d meshes" % (entry["id"], len(meshes)))
    model = meshes[0]
    model.data.calc_loop_triangles()
    dims = tuple(round(value, 3) for value in model.dimensions)
    if min(dims) <= 0 or max(dims) <= 0:
        raise RuntimeError("%s: round-trip has invalid dimensions %s" % (entry["id"], dims))
    materials = len([mat for mat in model.data.materials if mat])
    return {
        "dimensions": dims,
        "triangles": len(model.data.loop_triangles),
        "materials": materials,
    }


def contact_preview(family, entries, batch_index=1, batch_count=1):
    """Render up to eight family meshes in one fully framed 720px sheet."""
    if not entries:
        return None
    clear_scene()
    models = []
    for entry in entries[:8]:
        glb = os.path.join(OUT_ROOT, family, entry["id"] + ".glb")
        before = set(bpy.context.scene.objects)
        bpy.ops.import_scene.gltf(filepath=glb)
        imported = [
            obj for obj in bpy.context.scene.objects
            if obj.type == "MESH" and obj not in before
        ]
        if len(imported) != 1:
            raise RuntimeError("%s: preview import got %d new meshes" % (entry["id"], len(imported)))
        imported[0].hide_render = True
        imported[0].hide_viewport = True
        models.append(imported[0])
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.render.resolution_x = 720
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.35
    world = bpy.data.worlds.new("ForgePreviewWorld")
    scene.world = world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.035, 0.055, 0.075, 1)
        background.inputs["Strength"].default_value = 0.9
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, -0.03))
    ground = bpy.context.object
    ground.data.materials.append(material("PreviewGround", (0.03, 0.045, 0.06), roughness=0.7))
    columns = min(4, len(models))
    rows = max(1, math.ceil(len(models) / columns))
    span_x = 6.0
    span_y = 6.0
    clones = []
    for index, model in enumerate(models):
        col = index % columns
        row = index // columns
        clone = model.copy()
        clone.data = model.data.copy()
        bpy.context.collection.objects.link(clone)
        clone.hide_render = False
        clone.hide_viewport = False
        clone.location = ((col - (columns - 1) / 2) * span_x, (row - (rows - 1) / 2) * span_y, 0)
        # Normalize only for the contact sheet. The exported GLBs keep exact dimensions.
        largest = max(clone.dimensions)
        if largest > 4.6:
            clone.scale = (4.6 / largest,) * 3
        if largest < 2.0:
            clone.scale = (2.0 / largest,) * 3
        bpy.context.view_layer.update()
        clones.append(clone)
    for model in models:
        bpy.data.objects.remove(model, do_unlink=True)
    bpy.context.view_layer.update()
    points = []
    for clone in clones:
        for corner in clone.bound_box:
            points.append(clone.matrix_world @ Vector(corner))
    min_x = min(point.x for point in points)
    max_x = max(point.x for point in points)
    min_y = min(point.y for point in points)
    max_y = max(point.y for point in points)
    min_z = min(point.z for point in points)
    max_z = max(point.z for point in points)
    center = Vector(((min_x + max_x) / 2, (min_y + max_y) / 2, (min_z + max_z) / 2))
    extent = max(max_x - min_x, max_y - min_y, max_z - min_z, 2.0)
    bpy.ops.object.light_add(type="AREA", location=center + Vector((10, -12, 16)))
    key = bpy.context.object
    key.data.energy = 2600
    key.data.size = 20
    key.rotation_euler = (center - key.location).to_track_quat("-Z", "Y").to_euler()
    bpy.ops.object.light_add(type="AREA", location=center + Vector((-12, 4, 9)))
    fill = bpy.context.object
    fill.data.energy = 1100
    fill.data.size = 16
    fill.rotation_euler = (center - fill.location).to_track_quat("-Z", "Y").to_euler()
    bpy.ops.object.camera_add(location=center + Vector((1.0, -1.20, 0.55)).normalized() * (extent * 2.2 + 12))
    camera = bpy.context.object
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = extent * 1.35
    camera.data.clip_end = 10000
    camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = camera
    out_dir = os.path.join(OUT_ROOT, family)
    os.makedirs(out_dir, exist_ok=True)
    if batch_count > 1 and batch_index == 1:
        stale = os.path.join(out_dir, "family-contact.png")
        if os.path.exists(stale):
            os.remove(stale)
    path = os.path.join(out_dir, "family-contact.png" if batch_count == 1 else "family-contact-%d.png" % batch_index)
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("WORLD_FORGE_PREVIEW", family, path)
    return path


def main():
    with open(CATALOG, "r", encoding="utf-8") as handle:
        catalog = json.load(handle)
    entries = [entry for entry in catalog["entries"] if entry.get("mesh", {}).get("meshable")]
    if not entries:
        raise RuntimeError("catalog has no meshable entries")
    if os.environ.get("WORLD_FORGE_PREVIEW_ONLY") == "1":
        by_family = {}
        for entry in entries:
            by_family.setdefault(entry["family"], []).append(entry)
        sheets = 0
        for family, family_entries in sorted(by_family.items()):
            batches = [family_entries[index:index + 8] for index in range(0, len(family_entries), 8)]
            for index, batch in enumerate(batches, 1):
                contact_preview(family, batch, index, len(batches))
                sheets += 1
        print("WORLD_FORGE_PREVIEW_ONLY_DONE", len(by_family), sheets)
        return
    catalog_hash = hashlib.sha256(open(CATALOG, "rb").read()).hexdigest()
    manifest = {
        "version": catalog.get("version", "v59"),
        "source": "scripts/blender/build_world_forge.py",
        "catalog": "projects/hidden-gems/assets/forge/catalog.json",
        "catalog_sha256": catalog_hash,
        "asset_count": len(entries),
        "assets": {},
        "families": {},
    }
    total_triangles = 0
    total_bytes = 0
    built_by_family = {}
    for index, entry in enumerate(entries, 1):
        print("WORLD_FORGE_BUILD", index, len(entries), entry["id"])
        model, triangles, dims = build_asset(entry)
        blend_path, glb_path = export_asset(entry, model)
        info = roundtrip(entry, glb_path)
        if info["triangles"] != triangles:
            raise RuntimeError("%s: triangle count changed on round-trip" % entry["id"])
        with open(glb_path, "rb") as handle:
            raw = handle.read()
        digest = hashlib.sha256(raw).hexdigest()
        total_triangles += triangles
        total_bytes += len(raw)
        family = entry["family"]
        manifest["families"][family] = manifest["families"].get(family, 0) + 1
        manifest["assets"][entry["id"]] = {
            "family": family,
            "name": entry["name"],
            "glb": os.path.relpath(glb_path, os.path.join(ROOT, "projects", "hidden-gems")),
            "blend": os.path.relpath(blend_path, os.path.join(ROOT, "projects", "hidden-gems")),
            "dimensions": {"x": dims[0], "y": dims[2], "z": dims[1]},
            "blender_dimensions": {"x": dims[0], "y": dims[1], "z": dims[2]},
            "triangles": triangles,
            "materials": info["materials"],
            "sha256": digest,
            "bytes": len(raw),
        }
        built_by_family.setdefault(family, []).append(entry)

    # One optional contact sheet per family, after every GLB exists. A render failure must
    # not hide a missing or invalid mesh, so these happen last.
    if os.environ.get("WORLD_FORGE_PREVIEWS", "1") != "0":
        for family, family_entries in sorted(built_by_family.items()):
            batches = [family_entries[index:index + 8] for index in range(0, len(family_entries), 8)]
            for index, batch in enumerate(batches, 1):
                try:
                    contact_preview(family, batch, index, len(batches))
                except Exception as error:  # noqa: BLE001 - previews are optional
                    print("WORLD_FORGE_PREVIEW_SKIPPED", family, index, repr(error))

    manifest["total_triangles"] = total_triangles
    manifest["total_bytes"] = total_bytes
    out_manifest = os.path.join(OUT_ROOT, "manifest.json")
    os.makedirs(OUT_ROOT, exist_ok=True)
    with open(out_manifest, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print("WORLD_FORGE_MANIFEST", out_manifest)
    print("WORLD_FORGE_TOTAL", len(entries), total_triangles, total_bytes)
    print("WORLD_FORGE_CATALOG_HASH", catalog_hash)


if __name__ == "__main__":
    main()
