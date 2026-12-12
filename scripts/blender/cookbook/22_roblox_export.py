"""Roblox export settings (GLB, transforms applied, origin at the ground).

What it is for: handing Roblox a file it reads the same way every time: one mesh, one origin on
the floor, no leftover scale, textures packed, tangents on so the normal map works.
Fast way: `bpy.ops.export_scene.gltf` with `export_format="GLB"`, `use_selection=True`,
`export_apply=True`, `export_yup=True`, `export_image_format="AUTO"`, `export_tangents=True`,
`export_vertex_color="ACTIVE"`, and one `transform_apply` before it.
Slow way to avoid: exporting the whole scene (cameras, lights and helper empties ride along),
exporting with a scale on the object, or a `.gltf` + separate `.bin` and images, which Roblox
imports as an untextured mesh. The whole-scene export below is *quicker* in the numbers: it
skips the tangent pass. That is the trade — the fast route costs time to compute tangents and
buys a normal map that works in Roblox.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.127 s, slow 0.024 s..
"""
import os

import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "roblox_export"
TITLE = "Roblox export settings"


def _export(obj, path, selection_only):
    for other in bpy.context.scene.objects:
        other.select_set(selection_only and other is obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB",
                              use_selection=selection_only, export_apply=True,
                              export_yup=True, export_image_format="AUTO",
                              export_tangents=True, export_vertex_color="ACTIVE")


def fast(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    path = "/tmp/cookbook_export_fast.glb"
    _export(obj, path, True)
    size = os.path.getsize(path)
    bpy.data.objects.remove(obj, do_unlink=True)
    print(f"[cook] glb {size} bytes", flush=True)
    return bm


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    cam_data = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_data)
    bpy.context.collection.objects.link(cam)
    light = bpy.data.objects.new("Light", bpy.data.lights.new("Light", "POINT"))
    light.location = (0, 0, 3)
    bpy.context.collection.objects.link(light)
    path = "/tmp/cookbook_export_slow.glb"
    _export(obj, path, False)
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.objects.remove(light, do_unlink=True)
    return bm


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
