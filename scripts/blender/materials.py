"""A real PBR material library, baked to images, packed into the GLB (pass 123).

Eight looks, all procedural, no image files as input:

    forged_iron, dark_oak, leather, gilt_brass, salted_rope, cave_rock, gem_crystal, cloth

Each one is a node setup with four layers, in this order:
  1. base colour from noise / voronoi / wave / gradient, tuned per material;
  2. roughness and metallic from the same pattern, so the sheen follows the grain;
  3. normal detail from a bump built on the same noise, so the surface is not flat;
  4. edge wear from Geometry -> Pointiness, and grime in the crevices from Ambient Occlusion.

`bake(material, ...)` writes base colour, roughness and normal to PNGs with Cycles, then relinks
the images into the material, so `export_glb` packs them and Roblox reads a textured mesh with
no external file. `swatch(material, path)` renders the look alone on a sphere.

Run the whole library:

    bash scripts/blender/run_blender.sh --background --gpu-backend vulkan \
        --python scripts/blender/materials.py
"""
from __future__ import annotations

import json
import os

import bmesh
import bpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "projects", "hidden-gems", "assets", "original", "materials")

# key -> base colours and pattern settings. rgb values are linear-ish and read in EEVEE.
LIBRARY = {
    "forged_iron": dict(base=(0.30, 0.31, 0.33), second=(0.16, 0.15, 0.15), metallic=1.0,
                        rough=(0.28, 0.62), wear=(0.62, 0.63, 0.66), scale=9.0, kind="noise",
                        bump=0.35, grime=0.55),
    "dark_oak": dict(base=(0.20, 0.12, 0.07), second=(0.09, 0.05, 0.03), metallic=0.0,
                     rough=(0.45, 0.75), wear=(0.44, 0.30, 0.18), scale=5.0, kind="wave",
                     bump=0.55, grime=0.5),
    "leather": dict(base=(0.24, 0.13, 0.09), second=(0.11, 0.06, 0.05), metallic=0.0,
                    rough=(0.50, 0.80), wear=(0.48, 0.34, 0.24), scale=22.0, kind="voronoi",
                    bump=0.6, grime=0.65),
    "gilt_brass": dict(base=(0.72, 0.52, 0.18), second=(0.40, 0.26, 0.08), metallic=1.0,
                       rough=(0.18, 0.48), wear=(0.95, 0.83, 0.55), scale=12.0, kind="voronoi",
                       bump=0.25, grime=0.4),
    "salted_rope": dict(base=(0.44, 0.38, 0.28), second=(0.26, 0.22, 0.16), metallic=0.0,
                        rough=(0.62, 0.90), wear=(0.63, 0.58, 0.47), scale=30.0, kind="wave",
                        bump=0.7, grime=0.7),
    "cave_rock": dict(base=(0.26, 0.24, 0.23), second=(0.12, 0.11, 0.11), metallic=0.0,
                      rough=(0.55, 0.92), wear=(0.42, 0.39, 0.35), scale=4.0, kind="voronoi",
                      bump=0.85, grime=0.75),
    "gem_crystal": dict(base=(0.36, 0.72, 0.86), second=(0.10, 0.28, 0.44), metallic=0.15,
                        rough=(0.05, 0.24), wear=(0.75, 0.95, 1.0), scale=8.0, kind="voronoi",
                        bump=0.15, grime=0.2, emission=(0.20, 0.62, 0.85)),
    "cloth": dict(base=(0.34, 0.30, 0.34), second=(0.18, 0.16, 0.19), metallic=0.0,
                  rough=(0.68, 0.94), wear=(0.52, 0.48, 0.52), scale=40.0, kind="wave",
                  bump=0.45, grime=0.45),
}

ALL = tuple(LIBRARY.keys())


# ---------------------------------------------------------------- node helpers
def _node(nodes, kind, loc=(0, 0)):
    node = nodes.new(kind)
    node.location = loc
    return node


def _ramp(nodes, stops, loc=(0, 0)):
    ramp = _node(nodes, "ShaderNodeValToRGB", loc)
    elements = ramp.color_ramp.elements
    while len(elements) > len(stops):
        elements.remove(elements[-1])
    for i, (pos, colour) in enumerate(stops):
        if i >= len(elements):
            elements.new(pos)
        elements[i].position = pos
        elements[i].color = (*colour, 1.0) if len(colour) == 3 else colour
    return ramp


def _pattern(nodes, links, key, kind, scale, loc=(-1200, 0)):
    coord = _node(nodes, "ShaderNodeTexCoord", (loc[0] - 400, loc[1]))
    if kind == "voronoi":
        tex = _node(nodes, "ShaderNodeTexVoronoi", loc)
        tex.feature = "DISTANCE_TO_EDGE"
        tex.inputs["Scale"].default_value = scale
        links.new(coord.outputs["Object"], tex.inputs["Vector"])
        return tex.outputs["Distance"]
    if kind == "wave":
        tex = _node(nodes, "ShaderNodeTexWave", loc)
        tex.wave_type = "BANDS"
        tex.bands_direction = "Z"
        tex.inputs["Scale"].default_value = scale
        tex.inputs["Distortion"].default_value = 6.0
        tex.inputs["Detail"].default_value = 3.0
        links.new(coord.outputs["Object"], tex.inputs["Vector"])
        return tex.outputs["Fac"]
    tex = _node(nodes, "ShaderNodeTexNoise", loc)
    tex.inputs["Scale"].default_value = scale
    tex.inputs["Detail"].default_value = 8.0
    tex.inputs["Roughness"].default_value = 0.65
    links.new(coord.outputs["Object"], tex.inputs["Vector"])
    return tex.outputs["Fac"]


def build(key: str):
    """Build one library material and return it, unwrapping the node graph."""
    spec = LIBRARY[key]
    mat = bpy.data.materials.get(key) or bpy.data.materials.new(key)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()

    out = _node(nodes, "ShaderNodeOutputMaterial", (900, 0))
    bsdf = _node(nodes, "ShaderNodeBsdfPrincipled", (600, 0))
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    pattern = _pattern(nodes, links, key, spec["kind"], spec["scale"])

    # 1. base colour
    base = _ramp(nodes, [(0.0, spec["second"]), (1.0, spec["base"])], (-800, 260))
    links.new(pattern, base.inputs["Fac"])

    # 1b. a large-scale gradient over the object, so a long blade is darker at the root and
    # lighter at the tip: the cheapest way to stop a big surface reading flat
    coord = _node(nodes, "ShaderNodeTexCoord", (-1200, 480))
    grad = _node(nodes, "ShaderNodeTexGradient", (-1000, 480))
    grad.gradient_type = "LINEAR"
    links.new(coord.outputs["Object"], grad.inputs["Vector"])
    tone = _node(nodes, "ShaderNodeMixRGB", (-620, 320))
    tone.blend_type = "OVERLAY"
    tone.inputs["Fac"].default_value = 0.28
    links.new(base.outputs["Color"], tone.inputs["Color1"])
    links.new(grad.outputs["Color"], tone.inputs["Color2"])

    # 4a. wear on the exposed edges, from pointiness
    geometry = _node(nodes, "ShaderNodeNewGeometry", (-1200, -420))
    wear_mask = _ramp(nodes, [(0.48, (0.0, 0.0, 0.0)), (0.62, (1.0, 1.0, 1.0))], (-800, -420))
    links.new(geometry.outputs["Pointiness"], wear_mask.inputs["Fac"])
    wear_colour = _node(nodes, "ShaderNodeMixRGB", (-400, 200))
    wear_colour.blend_type = "MIX"
    wear_colour.inputs["Color1"].default_value = (*spec["base"], 1.0)
    wear_colour.inputs["Color2"].default_value = (*spec["wear"], 1.0)
    links.new(wear_mask.outputs["Color"], wear_colour.inputs["Fac"])
    links.new(tone.outputs["Color"], wear_colour.inputs["Color1"])

    # 4b. grime in the crevices, from ambient occlusion
    ao = _node(nodes, "ShaderNodeAmbientOcclusion", (-800, -160))
    ao.inputs["Distance"].default_value = 0.12
    ao.samples = 8
    grime_mask = _ramp(nodes, [(0.0, (1.0, 1.0, 1.0)), (1.0, (0.0, 0.0, 0.0))], (-560, -160))
    links.new(ao.outputs["AO"], grime_mask.inputs["Fac"])
    grime = _node(nodes, "ShaderNodeMixRGB", (-200, 120))
    grime.blend_type = "MULTIPLY"
    grime.inputs["Fac"].default_value = spec["grime"]
    links.new(wear_colour.outputs["Color"], grime.inputs["Color1"])
    links.new(grime_mask.outputs["Color"], grime.inputs["Color2"])
    links.new(grime.outputs["Color"], bsdf.inputs["Base Color"])

    # 2. roughness and metallic
    rough = _ramp(nodes, [(0.0, (spec["rough"][0],) * 3), (1.0, (spec["rough"][1],) * 3)], (-560, 20))
    links.new(pattern, rough.inputs["Fac"])
    links.new(rough.outputs["Color"], bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = spec["metallic"]

    # 3. normal detail from the same pattern
    bump = _node(nodes, "ShaderNodeBump", (300, -260))
    bump.inputs["Strength"].default_value = spec["bump"]
    bump.inputs["Distance"].default_value = 0.04
    links.new(pattern, bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    if spec.get("emission"):
        bsdf.inputs["Emission Color"].default_value = (*spec["emission"], 1.0)
        bsdf.inputs["Emission Strength"].default_value = 1.6

    mat["hg_key"] = key
    return mat


def library() -> dict:
    return {key: build(key) for key in ALL}


# ---------------------------------------------------------------- bake
def _cage(size=1.0):
    mesh = bpy.data.meshes.new("BakeMesh")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=size,
                              matrix=__import__("mathutils").Matrix())
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("BakeMesh", mesh)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.02, scale_to_bounds=True)
    bpy.ops.object.mode_set(mode="OBJECT")
    return obj


def _bake_image(obj, mat, kind: str, size: int, path: str):
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    image = bpy.data.images.new(os.path.basename(path), width=size, height=size, alpha=False)
    if kind == "normal":
        image.colorspace_settings.name = "Non-Color"
    node = nodes.new("ShaderNodeTexImage")
    node.image = image
    node.location = (-1400, -800)
    for other in nodes:
        other.select = False
    node.select = True
    nt.nodes.active = node
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 12
    scene.cycles.device = "CPU"
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    scene.render.bake.margin = 16
    scene.render.bake.use_clear = True
    if kind == "base":
        # A metal has no diffuse colour, so a DIFFUSE bake writes black. Bake the colour trend
        # through an Emission shader instead, then put the real surface back.
        out_node = next(n for n in nodes if n.type == "OUTPUT_MATERIAL")
        bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
        source = bsdf.inputs["Base Color"].links[0].from_socket if bsdf.inputs["Base Color"].links else None
        emission = nodes.new("ShaderNodeEmission")
        if source is not None:
            links.new(source, emission.inputs["Color"])
        else:
            emission.inputs["Color"].default_value = bsdf.inputs["Base Color"].default_value
        links.new(emission.outputs["Emission"], out_node.inputs["Surface"])
        bpy.ops.object.bake(type="EMIT", use_clear=True, margin=16)
        links.new(bsdf.outputs["BSDF"], out_node.inputs["Surface"])
        nodes.remove(emission)
    elif kind == "rough":
        bpy.ops.object.bake(type="ROUGHNESS", use_clear=True, margin=16)
    else:
        bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", use_clear=True, margin=16)
    image.filepath_raw = path
    image.file_format = "PNG"
    image.save()
    return image, node


def bake(key: str, size: int = 1024, out_dir: str | None = None) -> dict:
    """Bake base colour, roughness and normal for one material and wire the images back in."""
    out_dir = out_dir or os.path.join(OUT, key)
    os.makedirs(out_dir, exist_ok=True)
    mat = build(key)
    obj = _cage()
    obj.data.materials.append(mat)
    written = {}
    for kind in ("base", "rough", "normal"):
        path = os.path.join(out_dir, f"{key}-{kind}.png")
        image, node = _bake_image(obj, mat, kind, size, path)
        written[kind] = {"path": path, "size": size, "bytes": os.path.getsize(path)}
        # wire the baked image into the material so the GLB packs it
        nodes, links = mat.node_tree.nodes, mat.node_tree.links
        bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
        if kind == "base":
            links.new(node.outputs["Color"], bsdf.inputs["Base Color"])
        elif kind == "rough":
            links.new(node.outputs["Color"], bsdf.inputs["Roughness"])
        else:
            nmap = nodes.new("ShaderNodeNormalMap")
            links.new(node.outputs["Color"], nmap.inputs["Color"])
            links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    bpy.data.objects.remove(obj, do_unlink=True)
    written["material"] = key
    written["uv"] = "smart project, 16 px margin at 1024"
    return written


def apply_baked(mat, key: str, folder: str | None = None, prefix: str | None = None):
    """Relink the baked PNGs into a material, so the GLB carries images, not node trees."""
    folder = folder or os.path.join(OUT, key)
    prefix = prefix or key
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    for kind, socket in (("base", "Base Color"), ("rough", "Roughness")):
        path = os.path.join(folder, f"{prefix}-{kind}.png")
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        image = bpy.data.images.load(path, check_existing=True)
        image.colorspace_settings.name = "sRGB" if kind == "base" else "Non-Color"
        node = nodes.new("ShaderNodeTexImage")
        node.image = image
        links.new(node.outputs["Color"], bsdf.inputs[socket])
    normal_path = os.path.join(folder, f"{prefix}-normal.png")
    if os.path.exists(normal_path):
        image = bpy.data.images.load(normal_path, check_existing=True)
        image.colorspace_settings.name = "Non-Color"
        node = nodes.new("ShaderNodeTexImage")
        node.image = image
        nmap = nodes.new("ShaderNodeNormalMap")
        links.new(node.outputs["Color"], nmap.inputs["Color"])
        links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def ensure_library(size: int = 1024) -> dict:
    """Bake the whole library once if it is not on disk yet, then return the materials."""
    baked = {}
    for key in ALL:
        if not os.path.exists(os.path.join(OUT, key, f"{key}-base.png")):
            print(f"[mat] baking {key} at {size}", flush=True)
            baked[key] = bake(key, size)
            baked[key]["swatch"] = swatch(key, os.path.join(OUT, key, f"{key}-swatch.png"))
    return baked


def swatch(key: str, path: str, size: int = 512):
    """One bare sphere of the look, so a reviewer can judge it without the asset in the way."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    mat = build(key)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.9,
                                         location=(0, 0, 0.9))
    sphere = bpy.context.object
    sphere.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    world = bpy.data.worlds.new("W")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.04, 0.045, 0.05, 1)
    for name, loc, energy in (("Key", (2.4, -3.0, 3.4), 420), ("Fill", (-3.0, -1.4, 1.4), 140),
                              ("Rim", (0.0, 3.4, 2.6), 260)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.size = 2.4
        light = bpy.data.objects.new(name, data)
        light.location = loc
        light.rotation_euler = ((__import__("mathutils").Vector((0, 0, 0.9)) - __import__("mathutils").Vector(loc))
                                .to_track_quat("-Z", "Y").to_euler())
        bpy.context.collection.objects.link(light)
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 80
    cam = bpy.data.objects.new("Cam", cam_data)
    cam.location = (0.0, -3.4, 1.35)
    cam.rotation_euler = ((__import__("mathutils").Vector((0, 0, 0.9)) - cam.location)
                          .to_track_quat("-Z", "Y").to_euler())
    bpy.context.collection.objects.link(cam)
    scene.camera = cam
    scene.render.resolution_x = scene.render.resolution_y = size
    scene.render.filepath = path
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 48
    scene.cycles.device = "CPU"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    return path


def main():
    report = {}
    for key in ALL:
        report[key] = bake(key)
        report[key]["swatch"] = swatch(key, os.path.join(OUT, key, f"{key}-swatch.png"))
        print(f"[mat] {key}: {report[key]['base']['bytes']} + {report[key]['rough']['bytes']} + "
              f"{report[key]['normal']['bytes']} bytes", flush=True)
    with open(os.path.join(OUT, "materials.json"), "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
        handle.write("\n")
    print(f"[mat] wrote {os.path.join(OUT, 'materials.json')}")


if __name__ == "__main__":
    main()
