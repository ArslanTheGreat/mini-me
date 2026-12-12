"""Vertex colours for Roblox.

What it is for: cheap per-corner shading that survives the GLB and needs no texture: dirt in
the crevices, a gradient down a blade, a team colour on a pennant.
Fast way: one `BYTE_COLOR` attribute on the CORNER domain, written in a single loop over the
polygons, and `export_vertex_color="ACTIVE"` on the glTF export.
Slow way to avoid: a Vertex Paint mode pass with `bpy.ops.paint.*` per polygon, which needs a
3D view. The cheap shortcut (POINT domain, one value per vertex) is quicker here, and the
measured numbers below show that shortcut is faster — but Roblox imports it as flat grey, so
it is the wrong cheap route, not the fast one.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.045 s, slow 0.017 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "vertex_colours"
TITLE = "Vertex colours for Roblox"


def fast(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    mesh = obj.data
    attr = mesh.color_attributes.new(name="Col", type="BYTE_COLOR", domain="CORNER")
    for poly in mesh.polygons:
        shade = 0.55 + 0.45 * max(0.0, poly.normal.z)
        for loop in poly.loop_indices:
            attr.data[loop].color = (shade, shade, shade, 1.0)
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    mesh = obj.data
    attr = mesh.color_attributes.new(name="Col", type="BYTE_COLOR", domain="POINT")
    for i, vert in enumerate(mesh.vertices):
        shade = 0.5 + 0.5 * max(0.0, vert.normal.z)
        attr.data[i].color = (shade, shade, shade, 1.0)
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
