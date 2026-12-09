"""Build the Gem Muse bust as a project-owned Blender GLB.

Run headless:
  blender -b -P scripts/blender/muse_bust.py -- <out.glb>

The bust is a hero asset for the Muse gallery: head, gem hair, six shards, shoulders,
collar, chest gem and plinth. It is not loaded by the game; the live girl stays part-built.
"""

from __future__ import annotations

import math
import os
import sys

import bpy

out = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "gem_muse_bust.glb"
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)


def material(name: str, color: tuple[float, float, float], emission: float = 0.0,
             metallic: float = 0.0, roughness: float = 0.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission > 0:
        for key in ("Emission Color", "Emission"):
            if key in bsdf.inputs:
                bsdf.inputs[key].default_value = (*color, 1.0)
                break
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = emission
    return mat


skin = material("Skin", (0.91, 0.77, 0.66), roughness=0.55)
hair = material("Hair", (0.50, 0.91, 0.85), roughness=0.35)
dress = material("Dress", (0.12, 0.35, 0.31), roughness=0.7)
gem = material("Gem", (0.56, 0.96, 0.89), emission=2.5, roughness=0.15)
gold = material("Gold", (1.0, 0.84, 0.52), metallic=0.8, roughness=0.3)
stone = material("Stone", (0.10, 0.14, 0.19), roughness=0.85)
dark = material("Dark", (0.06, 0.09, 0.14), roughness=0.4)


def finish(obj, mat):
    obj.data.materials.append(mat)
    return obj


bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=0.55, location=(0, 0, 1.55))
head = finish(bpy.context.object, skin)
head.name = "Head"
head.scale = (1.0, 0.95, 1.05)

bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.18, depth=0.38, location=(0, 0, 1.06))
neck = finish(bpy.context.object, skin)
neck.name = "Neck"

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.50, 1.55))
face = finish(bpy.context.object, skin)
face.name = "Face"
face.scale = (0.45, 0.10, 0.30)

for side, x in (("L", -0.13), ("R", 0.13)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.045, location=(x, -0.56, 1.60))
    eye = finish(bpy.context.object, dark)
    eye.name = f"Eye{side}"

bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.55, location=(0, 0, 0.78))
shoulders = finish(bpy.context.object, dress)
shoulders.name = "Shoulders"
shoulders.scale = (1.15, 0.62, 0.55)

bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=0.60, location=(0, 0.06, 1.66))
cap = finish(bpy.context.object, hair)
cap.name = "HairCap"
cap.scale = (1.02, 1.0, 0.78)

for index in range(6):
    angle = math.radians(30 + index * 60)
    x = math.sin(angle) * 0.62
    y = math.cos(angle) * 0.62
    bpy.ops.mesh.primitive_cone_add(
        vertices=5, radius1=0.10, radius2=0.02, depth=0.60, location=(x, y, 1.80)
    )
    shard = finish(bpy.context.object, hair)
    shard.name = f"HairShard{index + 1}"
    shard.rotation_euler = (math.radians(28), 0, -angle)

bpy.ops.mesh.primitive_torus_add(major_radius=0.30, minor_radius=0.07, location=(0, 0, 1.02))
collar = finish(bpy.context.object, gold)
collar.name = "Collar"

bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.16, location=(0, -0.30, 0.92))
chest = finish(bpy.context.object, gem)
chest.name = "ChestGem"

bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.55, depth=0.18, location=(0, 0, 0.09))
plinth = finish(bpy.context.object, stone)
plinth.name = "Plinth"

bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, 0, 0))
root = bpy.context.object
root.name = "GemMuseBust"
for obj in bpy.context.scene.objects:
    if obj.type == "MESH":
        obj.parent = root

bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=False)
print("EXPORTED", out)
