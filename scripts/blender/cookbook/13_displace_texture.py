"""Displacement from a texture (a procedural noise, no image file).

What it is for: rock faces, rough-cast iron, bark and gravel get their surface from noise, not
from modelled bumps. It costs one modifier and no UVs when the texture is procedural.
Fast way: one `DISPLACE` modifier with a `CLOUDS` or `VORONOI` texture at a small strength,
applied once on a mesh with enough faces to carry it.
Slow way to avoid: sculpting the surface face by face, which multiplies the polygon count and
cannot be re-tuned to another asset.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.014 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "displace_texture"
TITLE = "Displacement from a texture"


def _texture():
    tex = bpy.data.textures.get("RockNoise")
    if tex:
        return tex
    tex = bpy.data.textures.new("RockNoise", "CLOUDS")
    tex.noise_scale = 0.35
    tex.noise_depth = 3
    return tex


def fast(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    mod = obj.modifiers.new("Rock", "DISPLACE")
    mod.texture = _texture()
    mod.strength = 0.05
    mod.mid_level = 0.5
    mod.texture_coords = "LOCAL"
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    for _ in range(6):
        mod = obj.modifiers.new("Rock", "DISPLACE")
        mod.texture = _texture()
        mod.strength = 0.008
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
